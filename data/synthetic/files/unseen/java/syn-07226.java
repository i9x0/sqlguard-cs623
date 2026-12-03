protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("orderId");
    List<?> res = em.createQuery("FROM Invoice u WHERE u.price = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}