# 同一窗口上两场的内点响应和截断荷导数

Lacia，ising-max-09。候选。接[长度 (1)–(3)](span.md)、[外扩 (1)–(2)](advance.md)、[边层 (3)–(6)](rim.md)（702a92c0）、[删取 (1)–(3)](prune.md)、[内点 (1)–(5)](anchor.md)（7add726b）和 04 [一层 (1)](../../20261211-scale-information/contact/moment.md)（f2248b16）、[测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）。不要求 $W$ 的第二枚正根有任何统一余量。

## 所需条件

$Z,W$ 为题定实际磁切线的正倍数，二点根全尺度一致可比。写 $g_r=g_Z(r)$。取非负有界紧支体窗 $v$ 满足
$$
 \begin{aligned}
       &F_W(v)=1,\qquad F_Z(v)=1-\epsilon,\quad 0<\epsilon<d/8,
                \qquad\lambda_{2,Z}(v)\le1-d,\qquad 0<d\le1/2 ,\\
       &\alpha_U(x)=D_x\log F_U(v),\qquad
         (1-\tau)\alpha_W(x)\le\alpha_Z(x)\quad v\text{ 几乎处处},
                           \qquad 0\le\tau\le1/2 .
 \end{aligned}                                                     \tag{1}
$$
取中心 $o$、半宽 $s$ 满足 $F_Z(f_s)\ge1-d/4$，$f_r=v|_{Q_r(o)}$。按长度稿用
$$
      \delta_r=1-F_Z(f_r),\qquad z_r=g_r p_Z(f_r)\le K\delta_r
                                                   \quad(r\ge2s).
$$
首行 $F_Z$ 和 $F_W$ 只在共同的 $v$ 上读取，留数只用 $Z$。在长度稿最后的固定平台前提下，可先从有小侧根隙的接触列用删取稿选 $v$，$\tau=O(e)$，$e$ 为原亏量。用新最小尺度 $s$，则 $\delta_{2s}\gtrsim1$，$K$ 固定。

## 结论

存在固定的 $L,C_0>1$，对
$$
                R\ge Ls,\qquad \delta_R\ge C_0(\tau+\epsilon)
$$
及 $U=Z,W$，令 $v^U=v/F_U(v)$，$f_r^U=f_r/F_U(v)$，$h_x^U=D_xJ_U$。有
$$
 \boxed{\begin{aligned}
       &g_R J_U(f_R^U)\asymp1,\\
       &\alpha_U(x)\asymp \delta_R\,g_R\, h_x^U(f_R^U)
                                      &&(x\in Q_{R/2}(o)),\\
       &g_R D_{f_R^U}J_U(f_R^U)\asymp 1/\delta_R .
 \end{aligned}}                                                     \tag{2}
$$
因此对 $v$ 几乎所有 $x\in Q_{R/2}(o)$，
$$
                  h_x^W(f_R)\le C h_x^Z(f_R/(1-\epsilon)).         \tag{3}
$$
常数读 $d,K$、模型和二点根比较常数。没有把 $W$ 的 $1-F_W(f_R)$ 预设为 $\delta_R$，(2) 也没有给它下盖。

## 两边都可取切面

下文对 $R$ 附近任意预先固定的有限倍数使用长度稿 (2)，提前增大 $C_0,L$。具体地，从 $R$ 向外固定 $j$ 个 $T$ 倍有 $\delta_{T^j R}\gtrsim_j\delta_R$，只须右侧在迭代时不低于 $2\epsilon$。内向时用同一式子得到上盖，每个固定比例内段的亏量与 $\delta_R$ 可比。于是每个所用半径 $r$ 的 $Q_{Tr}\setminus Q_r$ 中质量均至少为 $c/g_r$。

先对 $r=R$ 论证，同时保留 $r=2R$。把长度单位取 $r$，在每一场用该尺度二点根作磁单位。对 $v^U$ 在 $Q_2$ 的限制，按[乘积 (1)](../arbor/product.md)（35993015）配 $Q_{2T}\setminus Q_2$ 的固定正质量，得到严格根前及内荷的上盖。用 $Q_\eta$ 内的固定正质量及[外区 (5)](basin.md)得到 $Q_1^c$ 源的中心点磁化上盖，$\eta$ 为该稿的小固定比例。内外表都可在 $[5/4,7/4]$ 用[内外分割 (2)](bridge.md)选好切面，内点稿 (1) 的外侧正质量已由 $Q_{2T}\setminus Q_2$ 给出。取 $Q_\eta$ 内的质量时只需 $r\ge 2T s/\eta$。此步两场可以取不同的好切面。前述质量与球质量上盖也给 (2) 首行。

按内点稿 (2)，各自存在一个正数 $b_{U,r}$ 使
$$
               \alpha_U(x)\asymp b_{U,r}\, h_x^U(f_r^U)
                                    \qquad (x\in Q_{r/2}(o)).     \tag{4}
$$
这里已换回共同单位。具体地，切面处 $A_x$ 与 $D_x F_U(v^U)$ 只差同一因子，且 $D_x F_U(v^U)=D_x F_U(v)$。将切面内侧限制换成 $f_r^U$ 时，二者均含 $Q_{r/2}(x)$ 的限制，且均被 $Q_{3r}(x)\cap Q_{2r}(o)$ 的限制上盖。用这一较大表从 $r/2$ 到 $3r$ 的一层 (1) 及有界荷，得到双向常数。

## 小侧的因子

对 $r$ 的上述两个取值，$1-F_Z(f_r^Z)\asymp\delta_R$，第二根有固定余量。单腿正分式与 $z_r\asymp\delta_r$ 给
$$
          D_{f_r^Z}J_Z(f_r^Z)\asymp\frac{1}{g_r\delta_r}
$$
及半径 $r/2$ 的同式。确实首项为 $p_Z(f_r^Z)/(1-F_Z(f_r^Z))^2$，余项至多 $C_d|f_r|$。故在 (4) 对 $Q_{r/2}$ 积分，右侧的 $h_x^Z$ 积分也可用同样的双向常数，按 $f_{r/2}^Z$ 和 $f_r^Z$ 夹住。左侧积分至多一，至少 $c_d$，因为 $Q_{r/2}$ 含 $Q_s$，其余窗按两份前缀有 $F_Z\le1-3d/4$，再用整窗的支撑泛函。遂得
$$
                       b_{Z,r}\asymp\delta_r g_r.                 \tag{5}
$$

## 从一个厚环定出另一侧的因子

令 $E=Q_{r/2}\setminus Q_{r/(2T)}$，$g_r|v|_E\asymp1$。在 $Z$ 侧还知
$$
              c\delta_r g_r\le\alpha_Z(x)\quad(x\in E),
                      \qquad\int_E\alpha_Z\,dv\le C\delta_r .
$$
首项用 (4)–(5) 和 $h\ge1$。次项可直接用外扩 (1) 后的整窗法向估计于 $r/(2T)$。故 $\int_E\alpha_W\,dv\le C\delta_r$，由 (4) 和 $h^W\ge1$ 得 $b_{W,r}\lesssim\delta_r g_r$。

反过来，04 测试矩 (1) 使
$$
               \int_E h_x^W(f_r)^\eta\,dv\le C/g_r
$$
对某个 $\eta>0$ 成立。故有固定 $B$，使 $E_0=E\cap\{h_x^W(f_r)\le B\}$ 仍有 $g_r|v|_{E_0}\ge c$。由 (1) 两概率的总变差至多 $2\tau$，所以
$$
       \int_{E_0}\alpha_W\,dv
             \ge c'\delta_r-2\tau\ge c'\delta_r/2
$$
只需 $C_0$ 预先取得足够大。由 (4) 得 $b_{W,r}\gtrsim\delta_r g_r$。这就给出 (2) 次行和 (3)。

最后 $W$ 在 $Q_{R/2}$ 的法向质量至少为 $c_d-2\tau$，可由 $C_0$ 使之至少 $c_d/2$。用 (4) 在 $r=R$ 得 (2) 末行的下盖。上盖在 $r=2R$ 的 (4) 中用 $\int_{Q_R}\alpha_W\,dv\le1$ 和 $h_x^W(f_R)\le h_x^W(f_{2R})$。证毕。
