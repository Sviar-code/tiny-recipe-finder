import streamlit as st
import pandas as pd
import joblib
import json
from pathlib import Path

#This is the current recipe list, which persists between refreshes until a new search is conducted. 
if "currentrecipesdf" not in st.session_state:
    st.session_state["currentrecipesdf"] = []
if "lim_tags" not in st.session_state:
    st.session_state["lim_tags"] = []
if "lim_equipment" not in st.session_state:
    st.session_state["lim_equipment"] = []
if "lim_ingredients" not in st.session_state:
    st.session_state["lim_ingredients"] = []
if "lim_title" not in st.session_state:
    st.session_state["lim_titles"] = []
if "lim_allergens" not in st.session_state:
    st.session_state["lim_allergens"] = []

# Paths
BASE = Path(__file__).parent
SEARCHBY_PATH = BASE / "data" / "searchby.json"
RECIPES_PATH = BASE / "data" / "recipes.json"

#Page config
st.set_page_config(
    page_title="wiki-recipe-finder",
    page_icon="🍝",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items = {
    "About" : """
    To use the filters, click them and start typing. The filters are inclusive, 
    so type chicken to get recipes with chicken, chicken breast, chicken thigh, etc. 
    If you just want chicken thighs, type chicken thigh. 
    Make sure to type the singular form of whatever you want, without quantities. 
    The allergens filter box excludes recipes that have any of the specified allergens, 
    although make sure to verify the ingredients yourself, as there can always be mistakes."""
    })
@st.cache_data
def load_searchby():
    tagset = set()
    for tag in pd.read_json(RECIPES_PATH)["tags"]:
        tagset.update({name for name in tag})
    return {
        "tags": tagset
    }

@st.cache_data
def load_recipes():
    with open(RECIPES_PATH, 'r') as recipes_file:
        recipes_data = json.load(recipes_file)
    #recipes_d = pd.read_json(recipes_data)
    #recipes_da = recipes_data.sort_values(by="title")
        #tempdf = pd.read_json(recipes_file)
    #tempdf = tempdf.sort_values(by="title")
    return recipes_data
    
@st.cache_data
def load_recipes_useful():
    with open(RECIPES_PATH, 'r') as recipes_file:
        recipes_data = json.load(recipes_file)
    nameset = set()
    titleset = set()
    equipmentset = set()
    for dict in recipes_data:
        nameset.update({name for name in dict["ingredient_names"]})
        if "equipment" in dict.keys():
            equipmentset.update(dict["equipment"])
        titleset.add(dict["title"])
        #print(dict["title"])
    return {
        "ingredients" : nameset,
        "titles" : titleset,
        "equipment" : equipmentset
        }
        

#These are dictionaries, not dataframes. Once I get the code working 
#I'll convert them to dataframes, since dataframes are quicker to work with.
searchbydf = load_searchby()
recipesdf = load_recipes()
recipes_usefuldf = load_recipes_useful()

#Creating lists and sorting them alphabetically from the dictionaries
ingredients = sorted(recipes_usefuldf["ingredients"]).tolower()
equipment = sorted(recipes_usefuldf["equipment"]).tolower()
tags = sorted(searchbydf["tags"]).tolower()
titles = sorted(recipes_usefuldf["titles"]).tolower()

#A list of the EU 14 allergens + alpha-gal
allergens = sorted(["gluten", "crustaceans", "eggs", "fish", "peanuts", "soy", "milk",
"nuts", "celery", "mustard", "sesame", "sulphites", "lupin", "molluscs",
"alpha-gal"])

def sortinginput(superstringarray, substring):
    if substring is None or substring = "":
        return
    for i in superstringarray:
        if substring not in superstringarray[i]:
            superstringarray.remove(substring)
            

def home():
    st.header("Welcome to tiny-recipe-finder!")
    st.subheader("Filter by ingredients, allergens, tags, title, or equipment used.")
    filter_column, recipes_column = st.columns([1, 3])
    with filter_column:
        ingredients_text = st.text_input("Ingredients...", placeholder = "Search for ingredients.")
        if (ingredients_text
        for i in ingredients:
            if ingredients_
        ingredients_box = st.multiselect("Ingredients...", ingredients2, key="ingredients", select_all = False, wrap=True, accept_new_options=True)
        equipment_text = st.text_input("Equipment...", placeholder = "Search for equipment.")
        equipment_box = st.multiselect("Equipment...", equipment2, key="equipment", select_all = False, wrap=True, accept_new_options=True)
        tags_text = st.text_input("Tags...", placeholder = "Search for tags.")
        tags_box = st.multiselect("Tags...", tags2, key="tags", select_all = False, wrap=True, accept_new_options=True)
        titles_text = st.text_input("Title...", placeholder = "Search for a title.")
        titles_box = st.selectbox("Title...", titles2, key="gender", index=None, accept_new_options=True)
        allergens_text = st.text_input("Allergens...", placeholder = "Enter allergens to exclude.")
        allergens_box = st.multiselect("Allergens to avoid...", allergens2, key="allergens", select_all = False, wrap=True, accept_new_options=True)
        generate_button = st.button("Search", type="primary", icon="🔍", key="search_button")
    if generate_button:
        st.session_state["currentrecipesdf"] = []
        for j in range(len(recipesdf)):
            #if not all(key in recipesdf[j] for key in ["ingredients", "instructions", "title", "url"]):
                #break
            #If an aspect of a recipe meets the search criteria, the respective boolean remains true.
            #Otherwise, it's assigned false. If all of the checks are true, the recipe will get added.
            print("for loop 1")
            for i in range(len(ingredients_box)):
                print("for loop 2")
                if ingredients_box[i] not in recipesdf[j]["ingredient_names"]:
                    break
            else:
                for i in range(len(equipment_box)):
                    print("for loop 3")
                    if "equipment" not in recipesdf[j].keys() or equipment_box[i] not in recipesdf[j]["equipment"]:
                        break
                else:
                    for i in range(len(tags_box)):
                        print("for loop 4")
                        if tags_box[i] not in recipesdf[j]["tags"]:
                            break
                    else:
                        if titles_box is not None:
                            print("titles if/else")
                            if titles_box not in recipesdf[j]["title"]:
                                break
                        for i in range(len(allergens_box)):
                            print("for loop 5")
                            if allergens_box[i] in recipesdf[j]["allergens"]:
                                break
                        else:
                            print("last if else")
                            st.session_state["currentrecipesdf"].append(recipesdf[j])
    with recipes_column:
        print(len(st.session_state["currentrecipesdf"]))
        for i in range(len(st.session_state["currentrecipesdf"])):
            currDict = st.session_state["currentrecipesdf"][i]
            currSummary = currDict["summary"]
            number_column, main_column, plus_column, tab_column = st.columns([1,6, 1, 1])
            with number_column:
                st.subheader(i)
            with main_column:
                #title, summary(time on upper left, image on upper center, 
                #difficulty on upper right, url below, + in side panel, -> in side panel.
                time_column, num_ingredients, difficulty_column = st.columns([1, 1, 1])
                with st.container():
                    st.write(currDict["title"])
                with num_ingredients:
                    st.write("Number of ingredients: " + str(len(currDict["ingredients"])))
                with time_column:
                    if "time" in currSummary.keys():
                        st.write(currSummary["time"])
                    else:
                        st.write("Not available")
                with difficulty_column:     
                    if "difficulty" in currSummary.keys():
                        st.write(currSummary["difficulty"])
                    else:
                        st.write("Not available")
                with st.container():
                    st.write(currDict["url"])
            #with plus_column:
                #expand_recipe = st.button("Expand here", icon="⏬", key=("expand_here_" + str(i)))
            #with tab_column:
                #new_tab = st.button("Expand in new tab", icon="➡️", key=("new_tab_" + str(i)))
def full_recipe(dictionary):
    st.header(dictionary["title"])
    st.subheader("Ingredients -")
    st.write(dictionary["ingredients"])
    if "equipment" in dictionary.keys():
        st.subheader("Equipment -")
        st.write(dictionary["equipment"])
    st.subheader("Instructions -")
    st.write(dictionary["instructions"])
    if notes in dictionary.keys():
        st.subheader("Notes -")
        st.write(dictionary["notes"])
    if "warnings" in dictionary.keys():
        st.subheader("Warnings -")
        st.write(dictionary["warnings"])
    if (len(dictionary["allergens"] > 0)):
        st.subheader("Allergens -")
        st.write(dictionary["allergens"])
    else:
        st.subheader("No major allergens.")
    st.write("Note - always verify the ingredients yourself. \nThere may occasionally be false positives or false negatives.")
    if "tags" in dictionary.keys():
        if (len(dictionary["tags"] > 0)):
            st.subheader("Recipes tags -")
            tagsArray = []
            for i in range(len(dictionary["tags"])):
                tagsArray[i] = dictionary["tags"][i].removeprefix("Categories:")
            st.write(tagsArray)
    st.subheader("Borrowed and hopefully minimally modified from -")
    st.write(dictionary["url"])
##full_recipe(my_recipe)
    
pg = st.navigation([
    st.Page(home, title="Home", icon="🍝")
    #St.Page(new_recipe(my_recipe), title=(my_recipe["title"), icon="🍝")
])
pg.run()      
    
#title, summary(time on upper left, image on upper center, 
#difficulty on upper right, url below, + in side panel, -> in side panel.
#summary box, ingredients, equipment, instructions, 