import { savedReceipts, saveReceipt } from "./localReceipts";
import { formatDate } from "../date";
import React, { useEffect, useRef, useState } from "react";
import {
  ActivityIndicator,
  Alert,
  Image,
  Platform,
  View,
} from "react-native";
import * as ImagePicker from "expo-image-picker";
import * as FileSystem from "expo-file-system/legacy";
import { useSession } from "./session";
import { Button } from "../Action";
import { Pressable, Text, useUI } from "../ui";
import { useCatalog } from "../catalog/useCatalog";
import { ReceiptItemReview } from "./ReceiptItemReview";
import { SIMULATION_MODE, httpStatus } from "../api";
import { getDocumentScanner } from "./documentScanner";
import { ReceiptCaptureMock } from "./ReceiptCaptureMock";
import { filterReceiptsByCategory, type ReceiptCategoryFilter } from "./receiptCategories";
type Summary = {
  id: string;
  status: string;
  created_at: string;
  branch_id: string | null;
  category_code: "groceries" | "fuel" | "technology" | null;
};
type Receipt = {
  id: string;
  branch_id: string | null;
  category_code: "groceries" | "fuel" | "technology" | null;
  status: string;
  extracted_text: string | null;
  items: {
    id: string;
    description: string;
    line_total_eur: string | null;
    status: string;
  }[];
};
export function ReceiptsScreen({
  localityId,
  onLogin,
}: {
  localityId: string | undefined;
  onLogin: () => void;
}) {
  const session = useSession(),
    { t, styles: s } = useUI();
  const catalogue = useCatalog("groceries", localityId, false, { active: !!session.user, includePrices: false });
  const fuelCatalogue = useCatalog("fuel", localityId, false, { active: !!session.user, includePrices: false });
  const technologyCatalogue = useCatalog("technology", localityId, false, { active: !!session.user, includePrices: false });
  const stores = [...catalogue.stores, ...fuelCatalogue.stores, ...technologyCatalogue.stores];
  const products = [...catalogue.products, ...fuelCatalogue.products, ...technologyCatalogue.products];
  const categoryLabel = (code: string | null | undefined) =>
    code === "groceries" ? t("food") : code === "fuel" ? t("fuel") :
      code === "technology" ? t("technology") : t("receiptUnclassified");
  const categoryOptions: { value: ReceiptCategoryFilter; label: string }[] = [
    { value: "all", label: t("receiptCategoryAll") },
    { value: "groceries", label: t("food") },
    { value: "fuel", label: t("fuel") },
    { value: "technology", label: t("technology") },
    { value: "unclassified", label: t("receiptUnclassified") },
  ];
  const guest = session.ready && !session.user && Platform.OS !== "web";
  const [files, setFiles] = useState<string[]>([]);
  const [opened, setOpened] = useState<string>();
  const [rows, setRows] = useState<Summary[]>([]),
    [selected, setSelected] = useState<Receipt | null>(null),
    [categoryFilter, setCategoryFilter] = useState<ReceiptCategoryFilter>("all"),
    [draft, setDraft] = useState<ImagePicker.ImagePickerAsset | null>(null),
    [branch, setBranch] = useState<string | null>(null),
    [busy, setBusy] = useState(false),
    [scanning, setScanning] = useState(false),
    [error, setError] = useState(false),
    [submittedReceipt, setSubmittedReceipt] = useState<string | null>(null),
    [note, setNote] = useState<
      "" | "receiptCameraDenied" | "receiptUploadedRefreshFailed" | "receiptLimit" | "documentScanUnavailable"
    >("");
  const mounted = useRef(true),
    requestKey = useRef(""),
    draftRef = useRef<ImagePicker.ImagePickerAsset | null>(null);
  function discard() {
    const asset = draftRef.current;
    draftRef.current = null;
    setDraft(null);
    requestKey.current = "";
    if (
      asset?.uri &&
      FileSystem.cacheDirectory &&
      asset.uri.startsWith(FileSystem.cacheDirectory)
    )
      void FileSystem.deleteAsync(asset.uri, { idempotent: true }).catch(
        () => {},
      );
  }
  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
      const asset = draftRef.current;
      if (
        asset?.uri &&
        FileSystem.cacheDirectory &&
        asset.uri.startsWith(FileSystem.cacheDirectory)
      )
        void FileSystem.deleteAsync(asset.uri, { idempotent: true }).catch(
          () => {},
        );
    };
  }, []);
  async function load(quiet = false): Promise<boolean> {
    if (!quiet) {
      setError(false);
      setNote("");
      setBusy(true);
    }
    try {
      const r = await session.request<Summary[]>("/api/v1/receipts");
      if (mounted.current) setRows(r);
      return true;
    } catch {
      if (mounted.current && !quiet) setError(true);
      return false;
    } finally {
      if (mounted.current && !quiet) setBusy(false);
    }
  }
  useEffect(() => {
    setRows([]);
    setCategoryFilter("all");
    setSelected(null);
    setSubmittedReceipt(null);
    discard();
    setOpened(undefined);
    setFiles([]);
    if (session.user) void load();
    if (!guest) return;
    let active = true;
    setBusy(true);
    savedReceipts().then(result => {
      if (active) setFiles(result);
    }).catch(() => {
      if (active) setError(true);
    }).finally(() => {
      if (active) setBusy(false);
    });
    return () => { active = false; };
  }, [session.user?.id, guest]);
  useEffect(() => {
    if (branch && !stores.some((s) => s.id === branch)) setBranch(null);
  }, [stores, branch]);
  const scanner = getDocumentScanner();
  function useDraft(asset: ImagePicker.ImagePickerAsset) {
    discard();
    setSubmittedReceipt(null);
    draftRef.current = asset;
    setDraft(asset);
    requestKey.current = "receipt-" + Date.now() + "-" + Math.random().toString(36).slice(2);
  }
  async function scanDocument() {
    if (!scanner || scanning || busy) return;
    setError(false);
    setNote("");
    setScanning(true);
    try {
      const asset = await scanner.scanAsync();
      if (!asset) return;
      if (mounted.current) useDraft(asset);
      else await FileSystem.deleteAsync(asset.uri, { idempotent: true });
    } catch {
      if (mounted.current) setNote("documentScanUnavailable");
    } finally {
      if (mounted.current) setScanning(false);
    }
  }
  async function pick(camera: boolean) {
    setError(false);
    setNote("");
    try {
      if (camera) {
        const p = await ImagePicker.requestCameraPermissionsAsync();
        if (!p.granted) {
          setNote("receiptCameraDenied");
          return;
        }
      }
      const result = await (
        camera
          ? ImagePicker.launchCameraAsync
          : ImagePicker.launchImageLibraryAsync
      )({ mediaTypes: ["images"], quality: 0.85, exif: false });
      if (result.canceled) return;
      const asset = result.assets[0];
      if (asset.fileSize && asset.fileSize > 8 * 1024 * 1024) {
        setError(true);
        return;
      }
      useDraft(asset);
    } catch {
      setError(true);
    }
  }
  async function saveLocal() {
    if (!guest || !draft || busy) return;
    setBusy(true);
    setError(false);
    try {
      const uri = await saveReceipt(draft.uri);
      if (mounted.current) {
        setFiles(current => [uri, ...current]);
        setOpened(uri);
        discard();
      }
    } catch {
      setError(true);
    } finally {
      setBusy(false);
    }
  }

  function deleteLocal(uri: string) {
    Alert.alert(t("deleteReceipt"), t("deleteLocalPhoto"), [
      { text: t("cancel"), style: "cancel" },
      { text: t("deleteReceipt"), style: "destructive", onPress: async () => {
        setBusy(true);
        setError(false);
        try {
          await FileSystem.deleteAsync(uri, { idempotent: true });
          setFiles(current => current.filter(file => file !== uri));
          setOpened(undefined);
        } catch {
          setError(true);
        } finally {
          setBusy(false);
        }
      } },
    ]);
  }

  async function upload() {
    if (!draft || busy || scanning) return;
    setBusy(true);
    setError(false);
    setNote("");
    let created: { id: string };
    try {
      const form = new FormData();
      if (Platform.OS === "web")
        form.append(
          "file",
          await (await fetch(draft.uri)).blob(),
          draft.fileName ?? "receipt.jpg",
        );
      else
        form.append("file", {
          uri: draft.uri,
          name: draft.fileName ?? "receipt.jpg",
          type: draft.mimeType ?? "image/jpeg",
        } as unknown as Blob);
      if (branch) form.append("branch_id", branch);
      created = await session.request<{ id: string }>("/api/v1/receipts", {
        method: "POST",
        headers: { "Idempotency-Key": requestKey.current },
        body: form,
      });
    } catch (failure) {
      // The outcome is unknown if the response was lost. Keep the draft and its request key.
      if (mounted.current) {
        if (httpStatus(failure) === 429) setNote("receiptLimit");
        else setError(true);
        setBusy(false);
      }
      return;
    }
    // From here the receipt exists on the server; a refresh problem must not look like a failed upload.
    if (!mounted.current) return;
    discard();
    setSelected(null);
    setSubmittedReceipt(null);
    const [detailResult, listResult] = await Promise.allSettled([
      session.request<Receipt>("/api/v1/receipts/" + created.id),
      load(true),
    ]);
    if (mounted.current) {
      if (detailResult.status === "fulfilled") setSelected(detailResult.value);
      if (detailResult.status === "rejected" || listResult.status !== "fulfilled" || !listResult.value)
        setNote("receiptUploadedRefreshFailed");
      setBusy(false);
    }
  }

  async function detail(id: string) {
    setBusy(true);
    setError(false);
    try {
      const data = await session.request<Receipt>("/api/v1/receipts/" + id);
      if (mounted.current) setSelected(data);
    } catch {
      if (mounted.current) setError(true);
    } finally {
      if (mounted.current) setBusy(false);
    }
  }
  async function remove(id: string) {
    setBusy(true);
    setError(false);
    try {
      await session.request<void>("/api/v1/receipts/" + id, {
        method: "DELETE",
      });
      if (mounted.current) {
        setSelected(null);
        await load();
      }
    } catch {
      if (mounted.current) setError(true);
    } finally {
      if (mounted.current) setBusy(false);
    }
  }
  const status = (value: string) =>
    t(
      value === "DELETING"
        ? "receiptDeleting"
        : value === "NEEDS_REVIEW"
          ? "receiptReview"
          : value === "FAILED"
            ? "receiptFailed"
            : value === "PROCESSING"
              ? "receiptProcessing"
              : "receiptQueued",
    );
  if (!session.ready) return <ActivityIndicator />;
  if (!session.user && !guest)
    return (
      <View style={s.panel}>
        <Text style={s.meta}>{t("receiptLogin")}</Text>
        <Button primary label={t("login")} onPress={onLogin} />
      </View>
    );
  return (
    <View style={{ gap: 12 }}>
      <Text style={s.meta}>{t(guest ? "localPrivacy" : "receiptPrivacy")}</Text>
      {SIMULATION_MODE && Platform.OS === "web" && <ReceiptCaptureMock />}
      {scanner && <Button primary label={t("scanDocument")} disabled={busy || scanning} onPress={scanDocument} />}
      {scanning && <ActivityIndicator />}
      <View style={s.row}>
        <Button
          label={t("takeReceipt")}
          disabled={busy || scanning}
          onPress={() => pick(true)}
        />
        <Button
          label={t("chooseReceipt")}
          disabled={busy || scanning}
          onPress={() => pick(false)}
        />
      </View>
      {draft && (
        <View style={s.panel}>
          <Image
            accessibilityLabel={t("receiptPreview")}
            source={{ uri: draft.uri }}
            style={{ height: 220, width: "100%", resizeMode: "contain" }}
          />
          {!guest && <>
            <Text style={s.meta}>{t("receiptBranch")}</Text>
            <Pressable
              style={s.choice}
              accessibilityRole="radio"
              accessibilityState={{ checked: !branch }}
              aria-checked={!branch}
              onPress={() => setBranch(null)}
            >
              <Text>{t("branchUnknown")}</Text>
            </Pressable>
            {stores.map((store) => (
              <Pressable
                key={store.id}
                style={[s.choice, branch === store.id && s.selectedChoice]}
                accessibilityRole="radio"
                accessibilityState={{ checked: branch === store.id }}
                aria-checked={branch === store.id}
                onPress={() => setBranch(store.id)}
              >
                <Text>
                  {categoryLabel(store.category_code)} · {store.retailer_name} · {store.address}
                </Text>
              </Pressable>
            ))}
          </>}
          <Button
            primary
            label={t(guest ? "saveLocal" : "uploadReceipt")}
            disabled={busy}
            onPress={guest ? saveLocal : upload}
          />
          <Button label={t("cancel")} disabled={busy} onPress={discard} />
        </View>
      )}
      {guest ? files.map(uri => {
        const date = new Date(Number(uri.split("/").pop()!.split("-")[0]));
        return (
          <View key={uri} style={s.panel}>
            <Button label={date.toLocaleString()} disabled={busy}
              onPress={() => setOpened(opened === uri ? undefined : uri)} />
            {opened === uri && <>
              <Image accessibilityLabel={t("receiptPreview")} source={{ uri }}
                style={{ height: 420, width: "100%", resizeMode: "contain" }} />
              <Button label={t("deleteReceipt")} disabled={busy} onPress={() => deleteLocal(uri)} />
            </>}
          </View>
        );
      }) : <Button
        label={t("refresh")}
        disabled={busy}
        onPress={() => {
          if (selected) void detail(selected.id);
          else void load();
        }}
      />}
      {submittedReceipt !== null && submittedReceipt === selected?.id && <Text style={s.notice}>{t("receiptSubmitted")}</Text>}
      {busy && <ActivityIndicator />}
      {error && (
        <Text accessibilityRole="alert" style={s.notice}>
          {t(guest ? "localError" : "receiptError")}
        </Text>
      )}
      {note !== "" && (
        <Text accessibilityRole="alert" style={s.notice}>
          {t(note)}
        </Text>
      )}
      {selected && (
        <View style={s.panel}>
          <Text style={s.productName}>{status(selected.status)}</Text>
          <Text style={s.meta}>{categoryLabel(selected.category_code)}</Text>
          <Text style={s.meta}>{t("receiptReviewHelp")}</Text>
          {selected.items.map((item) => (
            <View key={item.id}>
              <Text>{item.description}</Text>
              {item.line_total_eur && (
                <Text style={s.meta}>
                  {item.line_total_eur} EUR · {t("unverified")}
                </Text>
              )}
              {item.status === "UNMATCHED" &&
                selected.status === "NEEDS_REVIEW" && selected.category_code && (
                  <ReceiptItemReview
                    receiptId={selected.id}
                    itemId={item.id}
                    receiptBranch={selected.branch_id}
                    categoryCode={selected.category_code}
                    products={products}
                    stores={stores}
                    onSubmitted={async () => {
                      setSubmittedReceipt(selected.id);
                      await detail(selected.id);
                    }}
                  />
                )}
              {item.status === "PENDING_REVIEW" && (
                <Text style={s.meta}>{t("receiptSubmitted")}</Text>
              )}
              {item.status === "VERIFIED" && (
                <Text style={s.meta}>{t("receiptVerified")}</Text>
              )}
              {item.status === "REJECTED" && (
                <Text style={s.meta}>{t("receiptRejected")}</Text>
              )}
            </View>
          ))}
          {selected.extracted_text && (
            <Text selectable style={s.meta}>
              {selected.extracted_text}
            </Text>
          )}
          <Button
            label={t("deleteReceipt")}
            disabled={busy || selected.status === "PROCESSING"}
            onPress={() => {
              if (Platform.OS === "web") {
                if (window.confirm(t("deleteReceiptConfirm")))
                  void remove(selected.id);
              } else
                Alert.alert(t("deleteReceipt"), t("deleteReceiptConfirm"), [
                  { text: t("cancel"), style: "cancel" },
                  {
                    text: t("deleteReceipt"),
                    style: "destructive",
                    onPress: () => remove(selected.id),
                  },
                ]);
            }}
          />
        </View>
      )}
      {!(guest ? files : rows).length && !busy && <Text style={s.meta}>{t("noReceipts")}</Text>}
      {!!rows.length && <>
        <View style={[s.row, { flexWrap: "wrap" }]}>
          {categoryOptions.map(option => (
            <Pressable key={option.value}
              accessibilityRole="radio"
              accessibilityState={{ checked: categoryFilter === option.value }}
              aria-checked={categoryFilter === option.value}
              style={[s.choice, categoryFilter === option.value && s.selectedChoice]}
              onPress={() => setCategoryFilter(option.value)}>
              <Text>{option.label}</Text>
            </Pressable>
          ))}
        </View>
        {filterReceiptsByCategory(rows, categoryFilter).map((row) => (
          <Button key={row.id}
            label={formatDate(row.created_at) + " · " + categoryLabel(row.category_code) + " · " + status(row.status)}
            disabled={busy} onPress={() => detail(row.id)} />
        ))}
      </>}
    </View>
  );
}
