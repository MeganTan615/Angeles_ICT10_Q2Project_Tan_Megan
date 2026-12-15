from pyscript import document

creator_name    = "Megan Tan"
creator_section = "Grade 10 - Emerald | AY 2026–2027"
fun_fact        = "I love Science!"

hobbies = ["Reading books", "Playing the piano", "Watching anime"]

def show_profile():

    document.getElementById("creator-name").innerHTML    = creator_name
    document.getElementById("creator-section").innerHTML = creator_section
    document.getElementById("fun-fact").innerHTML        = fun_fact

    hobbies_ul = document.getElementById("hobbies-list")
    hobbies_ul.innerHTML = ""

    for hobby in hobbies:
        li = document.createElement("li")
        li.className = "list-group-item"
        li.innerText = hobby
        hobbies_ul.appendChild(li)

show_profile()
