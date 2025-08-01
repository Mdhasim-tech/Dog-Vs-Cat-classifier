// app/page.js or components/UploadForm.js
"use client";
import { useState } from "react";
import './globals.css'

export default function Home() {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState("");

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    setImage(file);
    setPreview(URL.createObjectURL(file));
  };

  const handleSubmit = async () => {
    if (!image) return alert("Please upload an image first.");
    const formData = new FormData();
    formData.append("file", image);

    const res = await fetch("http://localhost:5000/predict", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setResult(data.prediction);
  };

  return (
     <div className="container">
      <div className="card">
        <h1 className="title">🐾 Cat vs Dog Classifier</h1>

        <input
          type="file"
          accept="image/*"
          onChange={handleImageChange}
          className="upload"
        />

        {preview && <img src={preview} alt="Preview" className="preview" />}

        <button onClick={handleSubmit} className="button">
          Predict
        </button>

        {result && <p className="result">Prediction: {result}</p>}
      </div>
    </div>
  );
}
