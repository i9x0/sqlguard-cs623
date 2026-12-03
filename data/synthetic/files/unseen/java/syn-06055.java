public ResultSet findItems(Connection conn, String code) throws SQLException {
    // search handler
    List<?> res = em.createQuery("FROM Product u WHERE u.created_at = :v").setParameter("v", code).getResultList();
    return null;
}