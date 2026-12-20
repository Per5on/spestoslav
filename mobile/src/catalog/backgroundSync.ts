import AsyncStorage from "@react-native-async-storage/async-storage";
import * as BackgroundTask from "expo-background-task";
import * as TaskManager from "expo-task-manager";
import { Platform } from "react-native";
import { SIMULATION_MODE } from "../api";
import { savedListKey } from "../localData";
import { syncCatalogs } from "./catalogData";
import { localSyncDay, shouldRunDailySync } from "./dailySync";

const taskName = "spestovnik-catalog-sync";
const lastSuccessKey = "spestovnik-catalog-sync:last-successful-day";
const scheduleVersionKey = "spestovnik-catalog-sync:schedule-version";
const enabled = Platform.OS === "android" && !SIMULATION_MODE;

if (enabled) {
  TaskManager.defineTask(taskName, async () => {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 40000);
    try {
      const now = new Date(Date.now());
      const lastSuccess = await AsyncStorage.getItem(lastSuccessKey);
      if (!shouldRunDailySync(lastSuccess, now))
        return BackgroundTask.BackgroundTaskResult.Success;
      const raw = await AsyncStorage.getItem(savedListKey);
      const locality = raw ? JSON.parse(raw)?.locality?.id : undefined;
      const ok = await syncCatalogs(typeof locality === "string" ? locality : undefined, controller.signal);
      if (!ok) return BackgroundTask.BackgroundTaskResult.Failed;
      await AsyncStorage.setItem(lastSuccessKey, localSyncDay(now));
      return BackgroundTask.BackgroundTaskResult.Success;
    } catch {
      return BackgroundTask.BackgroundTaskResult.Failed;
    } finally {
      clearTimeout(timer);
    }
  });
}

export async function enableCatalogSync() {
  if (!enabled || !await TaskManager.isAvailableAsync()) return;
  if (await BackgroundTask.getStatusAsync() !== BackgroundTask.BackgroundTaskStatus.Available) return;
  if (await TaskManager.isTaskRegisteredAsync(taskName)) {
    if (await AsyncStorage.getItem(scheduleVersionKey) === "2") return;
    await BackgroundTask.unregisterTaskAsync(taskName);
  }
  await BackgroundTask.registerTaskAsync(taskName, { minimumInterval: 15 });
  await AsyncStorage.setItem(scheduleVersionKey, "2");
}
