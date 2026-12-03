protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("name")[0];
    List<?> res = em.createQuery("FROM Ticket u WHERE u.email = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}