from flask import Flask, render_template, request, send_from_directory, redirect, url_for
import random, os
from werkzeug.utils import secure_filename
from functions import img_predict, get_diseases_classes, get_crop_recommendation, get_fertilizer_recommendation, soil_types, Crop_types, crop_list

app = Flask(__name__)
random.seed(0)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
STATIC_FOLDER = 'static'

dir_path = os.path.dirname(os.path.realpath(__file__))


# Disease Prevention Strategy Dictionary

prevention_strategies = {
    "Apple scab": [
        "Use resistant apple varieties.",
        "Apply fungicide during early leaf development.",
        "Prune trees to improve air circulation.",
        "Remove and destroy fallen leaves.",
        "Avoid overhead irrigation."
    ],
    "Apple Black rot": [
        "Remove mummified fruits and cankers.",
        "Prune infected branches in dormant season.",
        "Apply fungicide at petal fall.",
        "Ensure proper orchard sanitation.",
        "Avoid fruit injuries during handling."
    ],
    "Cedar apple rust": [
        "Remove nearby juniper/cedar trees (alternate hosts).",
        "Use rust-resistant apple varieties.",
        "Apply fungicides during early spring.",
        "Prune to increase air circulation.",
        "Avoid planting susceptible varieties near junipers."
    ],
    "healthy": [
        "Maintain balanced irrigation and fertilization.",
        "Prune regularly for structure and airflow.",
        "Mulch to retain soil moisture and reduce weeds.",
        "Monitor regularly for early pest/disease signs.",
        "Apply organic compost to improve soil health."
    ],
    "Blueberry healthy": [
        "Maintain soil pH between 4.5–5.5.",
        "Apply mulch to suppress weeds and conserve moisture.",
        "Prune annually to encourage new growth.",
        "Use drip irrigation to prevent leaf wetness.",
        "Fertilize based on soil tests."
    ],
    "Powdery mildew": [
        "Improve air circulation via pruning.",
        "Apply sulfur or potassium bicarbonate sprays.",
        "Remove infected plant debris.",
        "Water at the base to avoid leaf wetness.",
        "Avoid excess nitrogen fertilization."
    ],
    "healthy": [
        "Apply mulch to retain moisture.",
        "Water regularly and deeply during dry spells.",
        "Prune to maintain airflow and sunlight penetration.",
        "Protect trees from mechanical damage.",
        "Monitor for insect pests and manage promptly."
    ],
    "Cercospora leaf spot Gray leaf spot": [
        "Rotate crops yearly with non-hosts like soybeans.",
        "Use disease-resistant hybrids.",
        "Apply fungicides at V6–R1 stages if needed.",
        "Avoid dense planting to improve airflow.",
        "Remove infected crop residue after harvest."
    ],
    "Common rust": [
        "Plant resistant or tolerant corn varieties.",
        "Apply fungicide at first sign of rust pustules.",
        "Maintain optimal plant health with balanced nutrition.",
        "Remove volunteer corn plants from the field.",
        "Ensure proper plant spacing to reduce humidity."
    ],
    "Northern Leaf Blight": [
        "Use resistant hybrids for affected regions.",
        "Rotate crops to reduce inoculum levels.",
        "Apply fungicide during tasseling if symptoms appear.",
        "Eliminate corn debris after harvest.",
        "Avoid excessive nitrogen applications."
    ],
    "healthy": [
        "Rotate crops to reduce disease and pest cycles.",
        "Maintain soil fertility based on test results.",
        "Irrigate at key growth stages (V6, tasseling).",
        "Scout fields regularly for pests and disease.",
        "Use certified, high-quality seed."
    ],
    "Grape Black rot": [
        "Remove diseased leaves and berries.",
        "Apply fungicides early in the season.",
        "Train vines for better airflow and sunlight.",
        "Practice clean harvesting and post-harvest handling.",
        "Prune regularly to eliminate infected shoots."
    ],
    "Esca (Black Measles)": [
        "Avoid trunk wounds during pruning.",
        "Disinfect pruning tools between cuts.",
        "Remove and destroy infected wood.",
        "Improve vineyard drainage and airflow.",
        "Use certified disease-free planting material."
    ],
    "Leaf blight (Isariopsis Leaf Spot)": [
        "Apply appropriate fungicides early.",
        "Avoid overhead irrigation.",
        "Increase row spacing for better ventilation.",
        "Remove fallen leaves and debris.",
        "Prune to improve sunlight penetration."
    ],
    "healthy": [
        "Train vines properly to improve air circulation.",
        "Maintain weed-free vineyard floor.",
        "Monitor for pest or fungal outbreaks.",
        "Fertilize based on leaf and soil tests.",
        "Irrigate deeply but infrequently."
    ],
    "Orange___Huanglongbing (Citrus Greening)": [
        "Remove infected trees immediately.",
        "Control psyllid insect vectors.",
        "Use certified disease-free nursery stock.",
        "Apply insecticides during vector activity.",
        "Conduct regular tree inspections."
    ],
    "Orange___Healthy": [
        "Water trees deeply during drought.",
        "Apply balanced citrus-specific fertilizers.",
        "Mulch around base to conserve moisture.",
        "Prune to remove dead/diseased wood.",
        "Monitor for pests like psyllids and mites."
    ],
    "Bacterial spot": [
        "Apply dormant copper sprays before bud break.",
        "Prune out cankers and infected twigs.",
        "Avoid overhead irrigation.",
        "Plant resistant peach cultivars.",
        "Control leafhoppers and other vectors."
    ],
    "healthy": [
        "Irrigate properly during fruit development.",
        "Prune to allow light penetration and air movement.",
        "Mulch to retain soil moisture.",
        "Thin fruit to reduce stress on branches.",
        "Monitor for signs of disease or insect pests."
    ],
    "Bacterial spot": [
        "Use certified disease-free seeds and transplants.",
        "Apply copper-based sprays preventatively.",
        "Practice crop rotation with non-solanaceous crops.",
        "Avoid working in wet fields to reduce spread.",
        "Sanitize tools and equipment."
    ],
    "healthy": [
        "Water at base to keep foliage dry.",
        "Mulch to retain moisture and prevent weeds.",
        "Fertilize appropriately to avoid overgrowth.",
        "Stake plants to reduce contact with soil.",
        "Inspect for aphids and thrips regularly."
    ],
    "Early blight": [
        "Rotate crops to non-hosts like legumes.",
        "Apply fungicide at early signs of infection.",
        "Avoid overhead irrigation.",
        "Destroy infected plant debris post-harvest.",
        "Ensure proper plant spacing."
    ],
    "Late blight": [
        "Use certified, disease-free seed potatoes.",
        "Apply fungicides regularly during wet weather.",
        "Remove infected plants promptly.",
        "Practice proper hill formation to protect tubers.",
        "Avoid irrigation late in the day."
    ],
    "healthy": [
        "Fertilize based on soil test recommendations.",
        "Practice deep watering to promote strong tubers.",
        "Remove weeds to reduce disease harboring.",
        "Rotate crops yearly.",
        "Mound soil around stems for tuber protection."
    ],

    "Squash___Powdery_mildew": [
        "Apply sulfur or bicarbonate-based sprays.",
        "Ensure adequate plant spacing.",
        "Prune leaves to improve airflow.",
        "Avoid watering from above.",
        "Plant resistant varieties if available."
    ],
    "Leaf scorch": [
        "Remove infected leaves and debris.",
        "Apply protective fungicides in spring.",
        "Water early in the day to reduce leaf wetness.",
        "Improve spacing to enhance airflow.",
        "Avoid excess nitrogen."
    ],
    "healthy": [
        "Mulch to prevent soil splash and conserve moisture.",
        "Irrigate at base of plant to avoid foliage wetness.",
        "Rotate strawberry beds every 2–3 years.",
        "Use row covers to protect from pests.",
        "Inspect regularly for signs of fungal infections."
    ],
    "Bacterial spot": [
        "Use certified, disease-free seeds.",
        "Apply copper fungicides weekly when wet conditions persist.",
        "Avoid working with wet foliage.",
        "Remove infected leaves immediately.",
        "Practice crop rotation."
    ],
    "Early blight": [
        "Mulch around base to prevent splash-back.",
        "Rotate crops yearly.",
        "Apply fungicide at first sign of lesions.",
        "Prune lower leaves to increase air movement.",
        "Avoid overhead watering."
    ],
    "Late blight": [
        "Destroy infected plants immediately.",
        "Apply preventive fungicides during moist weather.",
        "Avoid watering foliage directly.",
        "Use resistant varieties where available.",
        "Space plants for airflow."
    ],
    "Leaf Mold": [
        "Reduce humidity in greenhouses or growing areas.",
        "Use fans or increase spacing.",
        "Apply chlorothalonil or mancozeb fungicides.",
        "Water in the morning so leaves dry by night.",
        "Remove affected leaves early."
    ],
    "Septoria leaf spot": [
        "Remove and dispose of infected leaves.",
        "Mulch to prevent soil splashing.",
        "Use fungicides like mancozeb or chlorothalonil.",
        "Ensure good air circulation.",
        "Avoid overhead irrigation."
    ],
    "Spider mites Two-spotted spider mite": [
        "Apply horticultural or neem oil.",
        "Introduce predatory mites.",
        "Spray with water to dislodge mites.",
        "Avoid plant stress via consistent watering.",
        "Monitor leaves regularly for webbing or stippling."
    ],
    "Target Spot": [
        "Rotate crops and remove debris.",
        "Apply fungicides during wet/humid conditions.",
        "Improve air circulation.",
        "Use disease-resistant varieties.",
        "Avoid excessive nitrogen application."
    ],
    "Tomato Yellow Leaf Curl Virus": [
        "Plant virus-resistant varieties.",
        "Use reflective mulches to deter whiteflies.",
        "Control whiteflies with insecticides or sticky traps.",
        "Remove infected plants promptly.",
        "Install insect netting in nurseries."
    ],
    "Tomato mosaic virus": [
        "Disinfect hands and tools regularly.",
        "Remove and destroy infected plants.",
        "Use resistant varieties.",
        "Avoid tobacco use while handling plants.",
        "Control aphid populations."
    ],
    "healthy": [
        "Stake plants to avoid soil contact.",
        "Water at the base early in the morning.",
        "Apply balanced fertilizers regularly.",
        "Mulch to reduce weeds and maintain moisture.",
        "Prune for better light and airflow."
    ]
}


# 🌿 Landing Page
@app.route('/', methods=['GET'])
def landing():
	return render_template('landing.html')

# 🏠 Main Dashboard
@app.route('/index', methods=['GET', 'POST'])
def index():
	return render_template('index.html')

# 🌾 Crop Recommendation
@app.route('/crop-recommendation', methods=['GET', 'POST'])
def crop_recommendation():
	if request.method == "POST":
		to_predict_list = request.form.to_dict()
		to_predict_list = list(to_predict_list.values())
		to_predict_list = list(map(float, to_predict_list))
		result = get_crop_recommendation(to_predict_list)
		return render_template("recommend_result.html", result=result)
	else:
		return render_template('crop-recommend.html')

# 💧 Fertilizer Recommendation
@app.route('/fertilizer-recommendation', methods=['GET', 'POST'])
def fertilizer_recommendation():
	if request.method == "POST":
		to_predict_list = request.form.to_dict()
		to_predict_list = list(to_predict_list.values())
		to_predict_list = list(map(float, to_predict_list))
		result = get_fertilizer_recommendation(
			num_features=to_predict_list[:-2],
			cat_features=to_predict_list[-2:]
		)
		return render_template("recommend_result.html", result=result)
	else:
		return render_template(
			'fertilizer-recommend.html', 
			soil_types=enumerate(soil_types),
			crop_types=enumerate(Crop_types)
		)

# 🍂 Crop Disease Prediction
@app.route('/crop-disease', methods=['POST','GET'])
def find_crop_disease():
	if request.method == "GET":
		return render_template('crop-disease.html', crops=crop_list)
	else:
		file = request.files["file"]
		crop = request.form["crop"]

		basepath = os.path.dirname(__file__)
		filename = secure_filename(file.filename.strip().replace(" ", ""))  # remove spaces
		file_path = os.path.join(basepath, 'uploads', filename)
		file.save(file_path)
		
		prediction = img_predict(file_path, crop)
		result = get_diseases_classes(crop, prediction)

		# 🔹 Add prevention info
		strategy = prevention_strategies.get(result, "No prevention strategy available.")

		print(filename)

		return render_template(
			'disease-prediction-result.html', 
			image_file_name=filename, 
			result=result,
			strategy=strategy
		)

# 📁 Serve uploaded images
@app.route('/uploads/<filename>')
def uploaded_file(filename):  
	return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
	app.run(debug=True)
