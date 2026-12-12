import * as FileSystem from "expo-file-system/legacy";

function directory() {
  if (!FileSystem.documentDirectory) throw new Error("Private storage unavailable");
  return FileSystem.documentDirectory + "guest-receipts/";
}

export async function savedReceipts() {
  const folder = directory();
  if (!(await FileSystem.getInfoAsync(folder)).exists) return [];
  const files = await FileSystem.readDirectoryAsync(folder);
  return files.filter(name => /^\d+-[a-z0-9]+\.jpg$/.test(name))
    .sort().reverse().map(name => folder + name);
}

export async function saveReceipt(uri: string) {
  const folder = directory();
  await FileSystem.makeDirectoryAsync(folder, { intermediates: true });
  const name = Date.now() + "-" + Math.random().toString(36).slice(2);
  const temporary = folder + name + ".part";
  const destination = folder + name + ".jpg";
  try {
    await FileSystem.copyAsync({ from: uri, to: temporary });
    await FileSystem.moveAsync({ from: temporary, to: destination });
    return destination;
  } catch (error) {
    await FileSystem.deleteAsync(temporary, { idempotent: true }).catch(() => {});
    throw error;
  }
}

export function clearSavedReceipts() {
  return FileSystem.deleteAsync(directory(), { idempotent: true });
}
