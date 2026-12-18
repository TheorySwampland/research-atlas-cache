# 任意紧簇的短距式与远部求积

接[有限环分离核](rigidity-profile.md)。本页 $B$ 是格倍率，$H=B^k$，$C_d$ 为能级 $d$ 的单次插入矩阵。所有断言在固定有限环的每个实坐标或复坐标上使用。复环可按实部、虚部在相同的实空间估计，基点保持实概率。

## 多点紧簇

若 $s$ 个点紧缩至原点，置

$$
 P_{\mathbf a}^f(\mathbf u)
   =L_f\!\left(\prod_{j=1}^s\tau_{u_j} M_{a_j}\right),\qquad
 P^{(k),f}_{\mathbf a}(\mathbf y)
   =C_f^k P_{\mathbf a}^f(H\mathbf y)\circ\bigotimes_j C_{a_j}^{-k}.
$$

各槽和前页一样是有限维向量槽。$\mathbf y$ 在分离紧集内，允许其中有一个点为零。由[前页 (2)、(5)](rigidity-profile.md)，相邻层误差在任意固定精度下快降，位置的任一坐标差分均有 $C_p L^Q r^{-p}$ 上盖。证明中 $L_f$ 只对全部读数的乘积使用一次，给定每个被移动的点，把它周围的盒重抽一次即可，所以不依赖簇中只有两点。局部插值给出光滑极限 $\mathcal C_{\mathbf a}^f$，并有

$$
 \mathcal C_{\mathbf a}^f(B\mathbf y)
             =C_f^{-1}\mathcal C_{\mathbf a}^f(\mathbf y)
                                  \circ\bigotimes_j C_{a_j}.
$$

对外点 $\mathbf x$ 在远离原点的分离紧集内，任意 $M>0$ 有足够大的 $D$ 使

$$
 K_{\mathbf a,\mathbf d}(r\mathbf y,\mathbf x)
      =\sum_{f\le D}K_{f,\mathbf d}(0,\mathbf x)
            \circ(\mathcal C_{\mathbf a}^f(r\mathbf y)\otimes1)
                     +O(r^M) \qquad (r\downarrow0).                  \tag{1}
$$

确实对 $J=\prod_{j=1}^s\tau_{u_j}M_{a_j}$，任一固定半范数由 $C(1+\max |u_j|)^p$ 控制，$p$ 可依赖半范数。把前页 (6) 的单个 $|u|$ 换成 $\max |u_j|$，最小簇内间距与其同阶，所有估计仍成立。若 $s=1$ 且唯一点在零，不用此展开，直接使用单点标记。不同分量在伸缩中的量级为 $r^{f-\sum a_j}$ 乘有界次对数，这由上式前的离散伸缩关系把 $r$ 移回 $[1,B]$ 即得。

设外部只有一枚翻号偶的能级 $e>0$，内部标记全为翻号偶。基点非真空偶能级有共同下界 $d_*>1$，使用[径向空间的偶传递](../../20261211-conformal-locality/radial/space.md)。对分离紧集的 $\mathbf x$ 与足够大的 $|z|$，

$$
 |K_{\mathbf a,e}(\mathbf x,z)|
      \le C |z|^{-e-d_*}(1+\log|z|)^c .                            \tag{2}
$$

用平移把第一点置零，令 $B^l\asymp |z|$，缩到 $z/B^l$ 在固定环带，内部位置成为一组半径 $B^{-l}$ 的点。用 (1)，真空项因 $\ell M_e=0$ 消失，其余 $f\ge d_*$。放回时内点的全部尺度幂相消，只余 $(B^l)^{-e-f}$。若只一内点，直接按两个标记的离散伸缩量级估计。当 $e\ge3$ 时 (2) 可积，且用速度 $O(|z|^2)$ 在远球面的积分也趋零。

## 直接在格单位的外部上盖

[前页 (1)](rigidity-profile.md)还给下列用法。若 $V$ 在全部能级 $<e$ 上 $L_d V=0$，且 $e>0$，则对翻号偶的 $V,J$ 有

$$
       |\ell(J\,\tau_u V)|
          \le C |J|_p |V|_p\,(1+|u|)^{-e-d_*+\delta}                \tag{3}
$$

每个 $\delta>0$ 允许选择固定 $p,C$。先将 $V$ 与 $J-\ell J$ 各按前页 (1) 截到足够大能级。对任一有余项的配对，在该余项周围重抽半宽 $|u|/3$，另一因子先按 $|u|/5$ 截断。由半范数控制可得预定的任意负幂。其余有限项的格点二点式由 (3)–(4) 的插值极限和离散缩放上盖为 $C |u|^{-a-b}(1+\log |u|)^c$，其中 $a,b$ 是对应两侧能级，且第一侧至少 $d_*$。所有操作仅付有限个固定半范数。若某一因子不是偶，只要另一因子为偶，可先取偶部。

同理对 $J=M_a(v)$ 有

$$
 \left|L_f\big(M_a(v)\tau_u V\big)\right|
          \le C |v|\,|V|_p(1+|u|)^{f-a-e+\delta}.                  \tag{4}
$$

这里 $V$ 可取任一具有所述低能消失的读数。保留首项时，若 $L_e V=w$，更有

$$
  L_f\big(M_a(v)\tau_u V\big)
        =\mathcal C_{a e}^f(u)[v,w]+O((1+|u|)^{f-a-e-\epsilon})     \tag{5}
$$

对某个 $\epsilon>0$ 成立，取邻接能级差的一小部分。前页的快速反向逼近可在 $|u|\asymp H$ 上使用，乘回规范只损有限幂。(3)–(5) 中涉及大平移的余项，先截断再取条件期望，避免把弱位置半范数误作一致上界。

## 与碰撞半径同时变化的求积

固定分离的外标记 $\mathbf d$，位置 $\mathbf x$ 取于固定分离紧集且 $H x_j\in\mathbb Z^3$。以下对翻号偶 $e\ge3$ 与翻号偶外标记使用。取紧支光滑径向函数 $\chi$，在单位球恒一。外部截断 $\zeta$ 也取此类。给定 $0<\beta<1$，$R\asymp H^\beta$，$\varepsilon=R/H$，置

$$
      h_\varepsilon(z)=1-\sum_{i}\chi((z-x_i)/\varepsilon).
$$

若 $V$ 翻号偶且全部 $d<3$ 读出为零，则对足够大的固定 $D$ 有

$$
\begin{split}
 &\sum_{u\in\mathbb Z^3} h_\varepsilon(u/H)
        \,\ell\left(\tau_u V\prod_i
                     \tau_{Hx_i} M_{d_i}(C_{d_i}^{-k}v_i)\right)\\
 &\qquad =
   \sum_{3\le e\le D} H^3
      \int h_\varepsilon(z)\,
             K_{\mathbf d,e}(\mathbf x,z)[\mathbf v,C_e^k L_e V]\,d^3z
         +o(1).                                                     \tag{6}
\end{split}
$$

此式的 $\beta$ 可任意小但先固定。右端的 $D$ 可随 $\beta$ 选取，不反过来限制 $\beta$。这点在分开内外两次估计时有用。

**先截掉无穷远。** 取很大的固定 $A>1$，在左端加入 $\zeta(u/H^A)$。由 (3)，外端乘积在一个固定半范数中至多付 $H^{Q_1}$，去尾代价至多 $C H^{Q_1-A(d_*-\delta)}$。取 $A$ 大到它趋零。右端相应的 $\zeta(z/H^{A-1})$ 可由 (2) 去掉，因 $H^3 C_e^k$ 至多为固定次对数。

**只保留有限能级。** 在每个剩余 $u$ 处，半宽 $c R$ 内无外标记。由[前页 (1)](rigidity-profile.md)分解 $V$ 并重抽这个小盒。逐项的余项上界为 $C_N H^{Q_2}R^{-N}$，$Q_2$ 固定，因只需控制 $\ell$ 的一个固定半范数、全部点的平移和外标记的规范。其它读数的远尾可先截去，付任意阶小量。先定 $N$ 使 $\beta N>Q_2+3A+1$，即得所需 $D$。对剩下的有限各项，用前页的反向逼近，最小距离至少 $R$，最大距离 $O(H^A)$，误差可取到求和后消失。

**格和换积分。** 给出高阶导数上盖。设 $\delta(z)=\min(1,\min_j |z-x_j|)$。在 $\delta(z)\gtrsim H^{\beta-1}$、$|z|\lesssim H^{A-1}$ 处，沿 $z$ 任一坐标的 $p$ 阶导数有

$$
      |\partial_j^p K_{\mathbf d,e}(\mathbf x,z)|
                          \le C_p H^{Q_3}\delta(z)^{-p}.             \tag{7}
$$

$Q_3$ 可与 $p$ 无关。确实，先用前页 (5) 的网格差分乘 $H^p$。在局部张量插值的 $j$ 方向，该阶导数消去任何次数低于 $p$ 的多项式，故只需固定多项同阶差分，代价至多 $C_p H^p$ 倍。由相邻层插值比较，取再现多项式次数远大于 $p$，其 $p$ 阶导数与光滑极限的误差可小于一，因 $\beta$ 已固定。故 (7) 只付差分原有的固定幂，不付随插值阶增长的额外 $H$ 幂。

乘两截断后，$p$ 阶导数上盖至多 $C_p H^{Q_3+(1-\beta)p}$。网距 $1/H$ 的规则求积误差由 $C_p H^{-p}$ 乘三坐标纯 $p$ 阶导数的一次范数之和控制，取 $p>3$。可在一个边长为 $1/H$ 整数倍的大周期盒展开 Fourier 级数，只有频率在 $2\pi H\mathbb Z^3$ 的项留下。在绝对值最大的坐标积分分部 $p$ 次再求和。故代价至多 $C_p H^{Q_3+3(A-1)-\beta p}$，乘 $H^3 C_e^k$ 后仍可令其趋零。证得 (6)。
