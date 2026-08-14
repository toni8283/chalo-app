import { BASE_URL  } from "../../config/api";

export const completeProfile = async(profileData) => {
    const response = await fetch(
        `${BASE_URL}/complete-profile/`,
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify(profileData)
        }
    );

    return await response.json();
};