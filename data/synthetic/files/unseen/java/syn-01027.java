protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("pid");
    List<?> res = em.createQuery("FROM Payment u WHERE u.created_at = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}