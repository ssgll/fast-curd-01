import bcrypt


class Encrypt:
    """
    哈希加密
    """

    @staticmethod
    def get_password_hash(password: str) -> str:
        """
        获取哈希密码
        :param password: 明文密码
        :return:返回哈希密码
        """
        password_bytes = password.encode("utf-8")
        salt = bcrypt.gensalt()
        hashed_psasword = bcrypt.hashpw(password_bytes, salt)

        return hashed_psasword.decode("utf-8")

    @staticmethod
    def verify_password_hash(password: str, password_hash: str) -> bool:
        """
        校验密码
        :param password: 明文密码
        :param password_hash: 哈希密码
        :return:是否一致
        """
        password_bytes = password.encode("utf-8")

        password_hash_bytes = password_hash.encode("utf-8")

        return bcrypt.checkpw(password_bytes, password_hash_bytes)
