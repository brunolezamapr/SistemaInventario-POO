
class ValidarPositivo:

  """Descriptor para asegurar que atributos numéricos sean estrictamente mayores a cero."""
  def __init__(self,nombre_atributo):
        self.nombre_atributo = nombre_atributo


  def __get__(self, instance, owner):
        if instance is None:
           return self
        return instance.__dict__.get(self.nombre_atributo)   

  def __set__(self, instance, value):
        if isinstance(value, bool) or not isinstance(value,(int,float)) or value <= 0:
          raise ValueError(f"El campo {self.nombre_atributo} debe ser un número positivo")
        instance.__dict__[self.nombre_atributo] = value



class ValidarNoNegativo:

  """Descriptor para asegurar que atributos numéricos sean estrictamente mayores a cero."""
  def __init__(self,nombre_atributo):
        self.nombre_atributo = nombre_atributo


  def __get__(self, instance, owner):
        if instance is None:
           return self
        return instance.__dict__.get(self.nombre_atributo)   

  def __set__(self, instance, value):
        if isinstance(value, bool) or not isinstance(value,(int,float)) or value < 0:
          raise ValueError(f"El campo {self.nombre_atributo} debe ser un número positivo")
        instance.__dict__[self.nombre_atributo] = value

      