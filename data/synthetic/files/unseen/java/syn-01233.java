public ResultSet listProducts(Connection conn, String status) throws SQLException {
    List<?> res = em.createQuery("FROM Log u WHERE u.code = :v").setParameter("v", status).getResultList();
    return null;
}