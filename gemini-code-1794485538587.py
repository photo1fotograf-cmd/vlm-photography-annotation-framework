import json
import hashlib

data = [
    {
        "id": "DN-0001",
        "author": "Dejan Nikolić",
        "orcid": "0009-0001-8586-6158",
        "date_annotated": "2026-12-16",
        "schema_version": "3.0",
        "layer1_factual": "A woman in a voluminous pink dress lies on her back on a staircase with a red carpet. The image is taken from directly above. Stone balustrades flank the left and right sides of the staircase.",
        "layer2_technical": {
            "summary": "Near-central symmetry. High global contrast; the darkening of the corners is partly a post-processing vignette (amount -52). Highlights +100 and shadows +48 were applied in RAW development, so clipping in the final file has not been verified.",
            "capture": {
                "date_captured": "2015-07",
                "camera": "Canon EOS 5D Mark II",
                "lens": "EF17-40mm f/4L USM",
                "format": "RAW (CR2)",
                "focal_length_mm": 20,
                "aperture": 5.6,
                "shutter": "1/60",
                "iso": 125,
                "exposure_mode": "manual",
                "metering": "pattern",
                "flash_fired": True,
                "flash_compensation_ev": 0
            },
            "illumination": {
                "type": "flash / strobe (EXIF: flash fired)",
                "direction": "top-down / overhead (author annotation)",
                "cct_k": None,
                "cri_ra": None,
                "cri_r9": None,
                "tlci": None,
                "ssi": None,
                "lighting_consistency": None,
                "measurement_basis": "unknown",
                "spectral_class": "U"
            },
            "processing": {
                "software": "Adobe Camera Raw 8.6; Adobe Photoshop CC",
                "camera_profile": "Adobe Standard",
                "wb_kelvin_set": 3750,
                "tint_set": 7,
                "exposure_ev": -0.95,
                "highlights": 100,
                "shadows": 48,
                "vignette_amount": -52,
                "crop": False
            },
            "skin_face_fidelity": {
                "instrument_reading": None,
                "mst_rating": None,
                "chart_delta_e00": None,
                "retouching_record": None
            },
            "qc_measurements": {
                "clipped_pixels_subject_pct": None,
                "mean_delta_e00_chart": None
            }
        },
        "layer3_context": "Dramatic portfolio portrait (fashion / wedding). Photographer's intent: corner shadows deepened to isolate the subject. Possible use: symmetry and bird's-eye-perspective tasks.",
        "layer4_decision": {
            "status": "conditional",
            "corrections": [
                "verify clipping on the final file",
                "keep spectral_class U unless the flash spectrum is measured or specified"
            ]
        },
        "rights": {
            "copyright_holder": "Dejan Nikolić",
            "image_license": "CC-BY-4.0",
            "recognisable_person": "to_be_assessed",
            "model_release_ai_training": None,
            "exif_stripped": True
        },
        "verification": {
            "annotator": "DN",
            "second_annotator": None,
            "status": "unverified"
        }
    },
    {
        "id": "DN-0002",
        "author": "Dejan Nikolić",
        "orcid": "0009-0001-8586-6158",
        "date_annotated": "2026-12-16",
        "schema_version": "3.0",
        "layer1_factual": "A man in a dark suit and a woman in a short white dress walk through a field at dusk. Both hold lit lanterns. City lights are visible in the blurred background.",
        "layer2_technical": {
            "summary": "Mixed lighting: cool ambient twilight (high CCT, bluish) and warmer light on the subjects. Shallow depth of field separates the subjects from the background. No camera-fired flash is recorded. Skin-tone fidelity not yet measured; AI-based denoise was applied in development, so noise in the final file does not reflect the sensor alone.",
            "capture": {
                "date_captured": "2024-05",
                "camera": "Canon EOS R6 Mark II",
                "lens": "EF85mm f/1.2L II USM",
                "format": "RAW",
                "focal_length_mm": 85,
                "aperture": 1.4,
                "shutter": "1/125",
                "iso": 200,
                "exposure_mode": "manual",
                "metering": "pattern",
                "flash_fired": False,
                "approx_focus_distance_m": 9.85,
                "depth_of_field_mm_calculated": 1121
            },
            "illumination": {
                "type": "twilight ambient + warm light on subjects",
                "sources": [
                    {
                        "role": "ambient",
                        "cct_k_est": 6500,
                        "basis": "visual estimate"
                    },
                    {
                        "role": "warm light on subjects",
                        "cct_k_est": 3200,
                        "basis": "visual estimate",
                        "origin": "unconfirmed: lanterns or an off-camera light (a radio-triggered flash may not be recorded in EXIF)"
                    }
                ],
                "ssi": None,
                "lighting_consistency": None,
                "lighting_consistency_est": "mixed_spatial",
                "measurement_basis": "estimated",
                "spectral_class": "U"
            },
            "processing": {
                "software": "Adobe Lightroom Classic 13.3; Adobe Camera Raw 16.3; Adobe Photoshop 25.9",
                "camera_profile": "Adobe Standard",
                "wb_kelvin_set": 6737,
                "tint_set": 4,
                "exposure_ev": -0.61,
                "highlights": -64,
                "shadows": 40,
                "vignette_amount": 0,
                "ai_enhance_flags": [
                    "Enhance Details applied",
                    "Enhance Denoise applied"
                ]
            },
            "skin_face_fidelity": {
                "instrument_reading": None,
                "mst_rating": None,
                "chart_delta_e00": None,
                "retouching_record": [
                    "AI Enhance Details",
                    "AI Enhance Denoise"
                ]
            },
            "qc_measurements": {
                "skin_roi_delta_e00": None,
                "shadow_noise_sd_L": None
            }
        },
        "layer3_context": "Romantic evening portrait; example of cool/warm mixed lighting. Use for lighting-colour tasks only after the origin of the warm light is confirmed.",
        "layer4_decision": {
            "status": "conditional",
            "corrections": [
                "confirm origin of the warm light",
                "assess colour cast on skin ROI",
                "do not use for noise benchmarks (AI denoise applied)"
            ]
        },
        "rights": {
            "copyright_holder": "Dejan Nikolić",
            "image_license": "CC-BY-4.0",
            "recognisable_person": "to_be_assessed",
            "model_release_ai_training": None,
            "exif_stripped": True
        },
        "verification": {
            "annotator": "DN",
            "second_annotator": None,
            "status": "unverified"
        }
    },
    {
        "id": "DN-0003",
        "author": "Dejan Nikolić",
        "orcid": "0009-0001-8586-6158",
        "date_annotated": "2026-12-16",
        "schema_version": "3.0",
        "layer1_factual": "A silver ring is in sharp close-up focus, apparently suspended in the air. In the background, a strongly blurred woman in a white dress reaches her hands toward the ring.",
        "layer2_technical": {
            "summary": "Very shallow depth of field with the focal plane on the ring (about 22 mm calculated from the approximate focus distance); background rendered as smooth blur. Soft, diffused light; EXIF records that a flash fired at -0.67 EV compensation, so the scene is not lit by window light alone. Flash role and modifier are not recorded.",
            "capture": {
                "date_captured": "2024-05",
                "camera": "Canon EOS R6 Mark II",
                "lens": "35 mm (model not recorded)",
                "format": "RAW",
                "focal_length_mm": 35,
                "aperture": 2.2,
                "shutter": "1/1000",
                "iso": 125,
                "exposure_mode": "manual",
                "metering": "pattern",
                "flash_fired": True,
                "flash_compensation_ev": -0.67,
                "approx_focus_distance_m": 0.47,
                "depth_of_field_mm_calculated": 22
            },
            "illumination": {
                "type": "diffused window light + flash (EXIF: flash fired)",
                "direction": None,
                "cct_k": None,
                "ssi": None,
                "lighting_consistency": None,
                "measurement_basis": "unknown",
                "spectral_class": "U"
            },
            "processing": {
                "software": "Adobe Photoshop 25.7",
                "develop_settings_in_sidecar": False
            },
            "skin_face_fidelity": {
                "instrument_reading": None,
                "mst_rating": None,
                "chart_delta_e00": None,
                "retouching_record": None
            },
            "qc_measurements": {
                "ring_sharpness_checked_at_100pct": None
            }
        },
        "layer3_context": "Creative wedding detail shot. Possible use: foreground/background separation and shallow depth-of-field tasks.",
        "layer4_decision": {
            "status": "conditional",
            "corrections": [
                "confirm the role of the flash (key or fill) and its modifier",
                "verify sharpness on the ring at 100%",
                "keep spectral_class U unless the light is measured or specified"
            ]
        },
        "rights": {
            "copyright_holder": "Dejan Nikolić",
            "image_license": "CC-BY-4.0",
            "recognisable_person": "to_be_assessed",
            "model_release_ai_training": None,
            "exif_stripped": True
        },
        "verification": {
            "annotator": "DN",
            "second_annotator": None,
            "status": "unverified"
        }
    }
]

filename = "pilot_annotations.jsonl"
with open(filename, "w", encoding="utf-8") as f:
    for record in data:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

with open(filename, "rb") as f:
    file_bytes = f.read()
    sha256_hash = hashlib.sha256(file_bytes).hexdigest()

print(f"File created (v3.0). SHA256: {sha256_hash}")
