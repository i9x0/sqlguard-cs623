public ResultSet listProducts(Connection conn, String pid) throws SQLException {
    List<?> res = em.createQuery("FROM Post u WHERE u.email = :v").setParameter("v", pid).getResultList();
    return null;
}