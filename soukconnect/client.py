

import re

MOTIF_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)

def validate_email(email):
      if re.fullmatch(MOTIF_EMAIL,email):
         return True
      else:
         raise ValueError("L'email n'est pas valide")

class Client:
    def  __init__(self,
   nom:str,
   email: str,
   ville: str,
   est_pro: bool=False
   ):
      if validate_email(email):
         if not nom or not nom.strip():
             raise ValueError("Le nom est obligatoire")
         self.nom=nom
         self.email=email.lower()
         self.ville=ville
         self._est_pro=est_pro
         

    def est_pro(self)->bool:
      return self._est_pro
      

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) ->str:
         return self._ville
   
    @nom.setter
    def nom(self, valeur: str) -> None:
        if not valeur or not valeur.strip():
            raise ValueError("Le nom est obligatoire")
        self._nom = valeur.strip()
    
    @ville.setter
    def ville(self, valeur: str) -> None:
        self._ville = valeur.strip()
   
    @email.setter
    def email(self,valeur: str) -> None:
      if validate_email(valeur):
         self._email=valeur.lower()
   
    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, Client) and self._email == autre._email

    def __hash__(self) -> int:
        return hash(self._email)
 