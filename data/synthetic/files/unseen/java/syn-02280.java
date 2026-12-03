protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("item")[0];
    List<?> res = em.createQuery("FROM Account u WHERE u.id = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}