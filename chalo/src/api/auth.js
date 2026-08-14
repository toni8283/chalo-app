import { BASE_URL } from "../../config/api";

export const generateOTP = async(phone) => {
  const response = await fetch(
    `${BASE_URL}/generate-otp/`,
    {
      method:"POST",
      headers: {
        "Content-Type":"application/json"
      },
      body:JSON.stringify({
        phone
      })
    }
  );
  return await response.json();
};