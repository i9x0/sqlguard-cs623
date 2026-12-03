protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("city")[0];
    List<?> res = em.createQuery("FROM Student u WHERE u.phone = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}