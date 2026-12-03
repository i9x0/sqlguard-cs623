protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String input = request.getParameterValues("orderId")[0];
    List<?> res = em.createQuery("FROM Invoice u WHERE u.status = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}