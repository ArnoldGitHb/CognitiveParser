export const parseRule = async (text) => {
  try {
    const res = await fetch("/parse-rule", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ text })
    });

    return await res.json();

  } catch (error) {
    console.error("API ERROR:", error);
    return { error: "Request failed" };
  }
};
