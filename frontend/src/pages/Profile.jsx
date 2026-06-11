import { useEffect, useState } from "react";
import API from "../services/api";

function Profile() {
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    try {
      const res = await API.get("/dashboard-summary");

      setProfile(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <h1>Profile</h1>

      {profile && (
        <>
          <p>
            <strong>Email:</strong> {profile.email}
          </p>

          <p>
            <strong>Current Dataset:</strong> {profile.current_dataset}
          </p>

          <p>
            <strong>Total Predictions:</strong> {profile.total_predictions}
          </p>

          <p>
            <strong>Last Prediction:</strong> {profile.last_prediction}
          </p>
        </>
      )}
    </div>
  );
}

export default Profile;
