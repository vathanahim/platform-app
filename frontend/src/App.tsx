import { useQuery } from "@apollo/client/react";
import { GET_PATIENTS } from "./graphql/queries";

type Patient = {
  id: string;
  name: string;
  email: string;
};

type GetPatientsResponse = {
  patients: Patient[];
};

function App() {
  const { loading, error, data } =
    useQuery<GetPatientsResponse>(GET_PATIENTS);

  if (loading) {
    return <p>Loading patients...</p>;
  }

  if (error) {
    return <p>Error loading patients: {error.message}</p>;
  }

  return (
    <main>
      <h1>Patient Dashboard</h1>

      <p>Total Patients: {data?.patients.length ?? 0}</p>

      <div className="patient-list">
        {data?.patients.map((patient) => (
          <div className="patient-card" key={patient.id}>
            <h2>{patient.name}</h2>
            <p>{patient.email}</p>
            <small>Patient ID: {patient.id}</small>
          </div>
        ))}
      </div>
    </main>
  );
}

export default App;