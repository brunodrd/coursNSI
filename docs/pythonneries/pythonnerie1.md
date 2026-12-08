La pythonnerie du jour
======================

À propos des classes
--------------------

On a appris en terminale à définir une classe de façon très simple. Voyez l'exemple de la classe `Chien` ci-dessous:


```python
class Chien:
    def aboyer(self):
        print('Woof woof !!')
```


```python
mon_1er_chien = Chien()
mon_1er_chien.aboyer()
```

    Woof woof !!


Bizarrerie
---------

On peut aussi définir une classe avec la fonction native `type` ! &#129322;


```python
ChienMechant = type(
    'ChienMechant',
    (),
    {'attaquer': lambda self: print("WOOF WOOF GRRRRRR @*##! miam !!")}
)
```


```python
mon_2eme_chien = ChienMechant()
mon_2eme_chien.attaquer()
```

    WOOF WOOF GRRRRRR @*##! miam !!

