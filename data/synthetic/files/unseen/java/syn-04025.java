public ResultSet listProducts(Connection conn, String email) throws SQLException {
    List<?> res = em.createQuery("FROM Device u WHERE u.score = :v").setParameter("v", email).getResultList();
    return null;
}