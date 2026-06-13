function toggleStatus(id){

fetch(`/toggle/${id}`,{
method:"POST"
})

.then(response => response.json())

.then(data=>{

const badge =
document.getElementById(
`badge-${id}`
)

if(data.status){

badge.innerText =
"Available"

badge.className =
"status-badge available"
}
else{

badge.innerText =
"Busy"

badge.className =
"status-badge busy"
}

document.getElementById(
"availableCount"
).innerText =
data.available_count

document.getElementById(
"busyCount"
).innerText =
data.busy_count

})

}


function searchMember(){

let input =
document.getElementById("searchBox")
.value.toLowerCase()

let cards =
document.querySelectorAll(
".member-card"
)

cards.forEach(card=>{

let text =
card.innerText.toLowerCase()

card.style.display =
text.includes(input)
? "flex"
: "none"

})

}