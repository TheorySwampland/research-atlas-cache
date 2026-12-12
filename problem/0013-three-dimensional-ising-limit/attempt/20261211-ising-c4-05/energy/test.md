# 有限根在多尺度环带上的测试

**ising-c4-05，条件证明。** 用[真面位移 (3)](normal.md)、[局部估计 (2)](block.md)、[近端二阶矩 (4)](measure.md)、[二阶原格 (1)–(10)](../second.md)、[清洁中转 (1)–(2)](../relay.md)和 t13s [全记录相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)。构造借鉴 [evolution 的外底面测试 (2)–(4)](../evolution/lower.md)。以下各式对实际磁切线一致，$g(r)=g_X(r)$ 取轴距 $r$ 处磁二点平方根，滑动幂为 $1/2<a\le b<3/4$，壁臂幂 $p>1$。平移有限根到原点，取 $A_h=A_h^0$ 为[三点稿](triple.md)的归一磁窗，$\delta_h=1/B_X^\circ(A_h,A_h)\asymp h^{-3}$。$P$ 表真面，$B_s$ 为其上半宽 $s$ 的方片。

取一组有限的二幂半径 $r$。对每个 $r$，$\phi_r$ 是支在 $r/2\le|y|\le 2r$ 上、$\|\phi_r\|_{L^2(dy)}\le1$ 的实光滑权。固定充分大的 $K$，各半径用同一个 $h\ll\min_r r/K$。设
$$
 \rho=r/K,\qquad Y_r=\frac{X_P(\phi_r)}{r g(r)},\qquad
 U_r=\Gamma_\xi(A_h,A_\rho),\qquad
 T_r=(\rho/h)^{3/2}U_r Y_r,\qquad
 Z_h(q)=\delta_h^{1/2}L_q u_{A_h}.
$$
这里 $U_r$ 是实面函数，无需同名的真空通量记号。对任一二次空间向量 $W$，有
$$
     \boxed{\qquad \sum_r |\langle T_r,W\rangle|^2
                              \le C_K\|W\|_2^2 . \qquad}           \tag{1}
$$
另取充分小固定 $c_0$ 及任意 $s\ge c_0 r$。$q$ 实光滑支在 $s/2\le|y|\le2s$，假定 $q\phi_r\ge0$。$K$ 可依赖 $c_0$ 取大。则有
$$
 \boxed{\quad
  \langle T_r,Z_h(q)\rangle
      \ge c K^{-(b-1/2)} r^{-7/2}\int q(y)\phi_r(y)\,dy
                -C(\rho/s)^p\|Z_h(q)\|_2 .
 \quad}                                                            \tag{2}
$$
$c,C$ 可依赖 $c_0$，与 $K$ 无关。$s<c_0r$ 的内端另见[内端测试](inner.md)。

## 原格的局部替身

所有尺度先乘同一放大倍数再取整。写 $b_*(u,v)$ 为两清洁点的条件协方差，坐标在同一竖轴、高度为 $u,v$，各除以同尺度 $g$。由[近端二阶矩 (4)](measure.md)及其后文，$u\ll v$ 时，
$$
       E b_*(u,v)^2\asymp (u/v)^3,\qquad
       E b_*(u,v)\asymp (u/v)\,g(v)/g(u).                           \tag{3}
$$
后式上盖用轴向镜像差，匹配下盖用从 $v+u$ 到 $C v$ 的割线，其中 $C$ 固定取大。$b_*$ 逐底面与一份只读 $B_{c v}$ 的非负函数可比，也与一份只读 $B_{C u}$ 外的非负函数可比，$c$ 小、$C$ 大固定。因此它与只读这两部分交集的函数也可比。做法是在第一份里把 $B_{C u}$ 的记录换成固定图样，用第二份作前后比较。水平中心可作相应平移。相乘时若各份支撑之间有足够大的固定倍缓冲，可逐份使用相对混合。下文将 $b_*$ 直接写在估计里，均按这一方式局部化。

$U_r$ 与 $b_*(h,\rho)$ 逐底面可比，按清洁 Harnack 对窗内各点应用即可。若底面改动限于 $B_m$ 之外，$m\gg\rho$，则 $U_r$ 的变化至多
$$
                      C b_*(h,\rho)(\rho/m)^p .                     \tag{4}
$$
确实在半宽 $c\rho$ 内把 $A_h$ 换为侧顶面预测，减中点后上盖为 $C b_*(h,\rho)$。$A_\rho$ 在清洁小盒作有界替身。给出 $B_m$ 内记录，两张整面的补法对半宽 $C\rho$ 内联合律只产生 $O((\rho/m)^p)$ 的相对误差，见[远表补全](profile.md)。对两有界替身的协方差相减即可。

## 各测试间的配对

面磁二点的行和上盖 $C r^2 g(r)^2$ 给 $\|Y_r\|_2\le C$。由 (3) 和分离混合，$\|T_r\|_2\le C$。设 $R\gg Kr$，$\rho'=R/K$。把长段在 $\rho$ 及 $C_1r$ 处切开，略去中间一份一致有界的因子，得
$$
         U_R\le C b_*(h,\rho)b_*(C_1 r,\rho').
$$
取 $C_1$ 大固定，长段的后一因子可取在 $Y_r$ 所读区域以外和 $Y_R$ 所读区域以内的局部替身。因此
$$
 \begin{aligned}
    |\langle T_r,T_R\rangle|
     &\le C(\rho\rho'/h^2)^{3/2}
                  (h/\rho)^3 (r/\rho')^{1+a}
       \le C_K (r/R)^{a-1/2}.
 \end{aligned}
$$
这里对四份非负读数分别使用相对混合，第二个 $b_*$ 只算一次矩。其余可比档直接用 Cauchy。因 $a>1/2$，Gram 矩阵绝对行和一致有界，给 (1)。

## 移动外环带

固定小数 $\gamma>0$，令 $\bar U_{r,s}=E[U_r\mid X_{B_{\gamma s}}]$。由 (4)、(3) 及 $Y_r$ 和 $B_{c\rho}$ 的分离，有
$$
      (\rho/h)^{3/2}\| (U_r-\bar U_{r,s})Y_r\|_2\le C(\rho/s)^p .
                                                                    \tag{5}
$$
特别 $\bar U_{r,s}\asymp b_*(h,\rho)$ 在原格上逐图样成立，因为 $B_{c\rho}\subset B_{\gamma s}$。这一步取 $K$ 大于只依赖 $c_0,\gamma$ 的门槛。

先考虑 $s\in[r/8,8r]$，$\gamma$ 取到使 $B_{\gamma s}$ 和环带 $[r/3,3r]$ 保持固定比例缓冲。对非负光滑 $\varphi$ 支在该环带内，令 $B^t$ 为 $X_P(\varphi)$ 移到高度 $t$，$0<t<c r$。则
$$
 E[\bar U_{r,s}\Gamma_\xi(B^t,A_h)]\ge
      c(h/\rho)^3(\rho/r)^{1+b}(t/r)g(r)\int\varphi .             \tag{6}
$$
在原格上，对环带点 $y$，以根的竖轴上高度 $C_2\rho,c_2 r$ 两点作[清洁中转](../relay.md)，$C_2$ 大、$c_2$ 小固定，$K$ 充分大。由中转下盖、贴壁下盖及清洁 Harnack，
$$
 \Gamma_\xi(\sigma_{(y,t)},A_h)
    \ \ge\ c\,b_*(h,\rho)b_*(C_2\rho,c_2 r)\,a_{(y,t)}(c_3r).
$$
末项为点 $(y,t)$ 在半宽 $c_3r$ 处的侧顶面振幅，$c_3$ 固定小，缩小 $t$ 的范围即可。其平均至少为 $c(t/r)g(r)$，由[贴壁 (1)](../wall.md)与同轴镜像差，如 (3)。乘 $\bar U_{r,s}$ 后，三份互隔非负因子各自求平均，得 $(h/\rho)^3$、$(\rho/r)g(r)/g(\rho)$ 及 $(t/r)g(r)$。中项至少为 $c(\rho/r)^{1+b}$，证 (6)。

上述 (1)、(5)、(6) 对任意固定正几何传到切线。$Y_r,B^t$ 及有限磁窗用磁矩上盖和面迹的均方逼近，$U_r$ 及 $\bar U_{r,s}$ 用[整面](../../20261211-tangent-uniqueness/fk/sharp.md)和[面片](../../20261211-tangent-uniqueness/fk/subplane.md)的强收敛。$\bar U_{r,s}$ 对固定几何有统一上确界，(1) 传递时先用 Wick 高矩截断 $Y_r$。不传递原格各份上盖本身。

对 $s\in[r/8,8r]$ 的有号 $q$，有
$$
    \langle \bar U_{r,s} X_P(\phi_r),L_q u_{A_h}\rangle
          =\lim_{t\downarrow0}
             \frac{E[\bar U_{r,s}\Gamma_\xi(X^t(q\phi_r),A_h)]}{2t}.
                                                                    \tag{7}
$$
这里 $X^t(q\phi_r)$ 仍指平移后的面窗。对在磁窗支撑附近恒定的 $q$，这是[互隔片移动 (3)](normal.md)，加上给定面后上下两侧独立。去截断同 [evolution 外底面稿 (3)](../evolution/lower.md)。对一般 $q$，取宽 $l$ 的光滑有界重数分割，将 $\phi_r$ 分成小片。在每片配对中以中心值局部取代 $q$，差的 $L$ 范数为 $O_h(l^{3/2})$，由[局部估计 (2)](block.md)，小片磁窗范数为 $O_{\phi_r}(l^{2-b})$，总误差消失。右侧的中心值和趋于权 $q\phi_r$ 的配对，因取一枚在整个磁窗环带恒一、在 $B_{\gamma s}$ 邻域为零的固定速度，导数是面磁窗的连续线性泛函。由此得 (7)。

将 $q\phi_r\ge0$ 代入 (6)、(7)，乘 $(\rho/h)^{3/2}\delta_h^{1/2}/(r g(r))$，得到 (2) 主项。若 $s$ 不在 $[r/8,8r]$，$q$ 支撑同时远离 $\phi_r$ 及 $B_{\gamma s}$，(7) 两侧均为零，即使后两片相交也一样，按[局部链式法则 (4)](chain.md)取常数预测即可。最后用 (5) 换回 $U_r$，证 (2)。
