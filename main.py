import requests

def tester_requete(url:str):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print("Requête réussie !")
            print("Contenu de la réponse :")
            print(response.text)
        else:
            print(f"Erreur lors de la requête : {response.status_code}")
    except Exception as e:
        print(f"Une erreur s'est produite : {e}")
        
if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com/posts/1" 
    tester_requete(url)