function openTextbooks() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open("quizroom-device-textbooks", 1);
    request.onupgradeneeded = () => request.result.createObjectStore("textbooks");
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

async function useTextbooks(mode, operation) {
  const database = await openTextbooks();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction("textbooks", mode);
      const request = operation(transaction.objectStore("textbooks"));
      transaction.oncomplete = () => resolve(request.result);
      transaction.onabort = () => reject(transaction.error);
    });
  } finally {
    database.close();
  }
}

export function getTextbook(key) {
  return useTextbooks("readonly", store => store.get(key));
}

export function storeTextbook(key, file) {
  return useTextbooks("readwrite", store => store.put(file, key));
}
