# 保留换入记录的平方根实现

**ising-05，条件证明。** 采用[外部实现稿](../information/root.md)的设定、全部输入和格上式 (3)。$a,b,o$ 分别是 $U,B$ 和余部，$\xi=(a,b,o)$。令 $\nu_o=\pi(db\mid o)$，$r=d\pi(db\mid a,o)/d\nu_o$，$\Pi=E[\cdot\mid a,o]$。以下给出同时控制整族重采样的版本。$X$ 为固定的一条实际切线。

## 结论

在独立的均匀变量 $\zeta\in[0,1]$ 上按 $\nu_o$ 取 $b_\zeta=b_\zeta(o)$，写 $\xi_\zeta=(a,b_\zeta,o)$。对面函数 $v$ 记 $v'=v(\xi_\zeta)$。有联合可测的上侧外部读数 $J_\zeta$，每份都只依赖小半盒外开正侧，且一致满足 $0<c\le J_\zeta\le C$。对只读大半盒内部正高度的任意有界实读数 $F$，
$$
 \boxed{\quad
   v_\zeta:=u_{J_\zeta}=\sqrt{r'/r},\qquad
   u_{J_\zeta F}=v_\zeta u_F',\qquad
   \int_0^1 v_\zeta^2 w'\,d\zeta=\frac{\Pi w}{r}.
 \quad}                                                            \tag{1}
$$
$u_F=E[F\mid\xi]$。后式对任意可积面函数 $w$ 成立，每式按所用读数在联合律下几乎处处理解。前两式允许可积 $F$，因为 $\xi_\zeta$ 在联合律下的边际为 $r^{-1}\pi$，有一致两边界。特别
$$
 \int_0^1 v_\zeta^2\,d\zeta=1/r,\qquad
 \Gamma_\xi(F,J_\zeta)=v_\zeta(u_F'-u_F).                          \tag{2}
$$

## 格上式与扩大的联合极限

取 $\pi_n$ 为原格面律，给定 $o_n$ 后在 $\nu^n_{o_n}$ 下独立抽一枚 $b'_n$，不先对它平均。给定 $\xi_n,b'_n$，上侧仍为 $K_{\xi_n}$。取
$$
 J_n=D_n(S_n)\sqrt{r'_n/r_n}.
$$
由[外部稿 (3) 后](../information/root.md)，$J_n$ 只读 $S_n,b_n,o_n,b_n'$，一致有正上下盖，且
$$
 E[J_n F_n\mid\xi_n,b'_n]=\sqrt{r'_n/r_n}\,u_{F_n}(\xi_n').
                                                                    \tag{3}
$$
对 $(X_n,\xi_n)$ 的任意有界连续柱函数 $H$ 和 $b'_n$ 的有界连续柱函数 $k$，
$$
 E[H k(b'_n)]=E[H E(k(b_n)\mid o_n)] .
$$
按[片迹 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)，内条件均值在共同耦合中强收敛。故扩大后的联合极限恰为 $X,\xi$ 另给出条件独立的 $b'\sim\nu_o$。这里每份片记录可取该片内部可数个矩形读数，边线不另加资料。联合紧性由各边际给出。再沿子列加入 $J_n$ 的弱极限 $Z$。

式 (3) 右端的无撇函数在真实面律下强收敛，由[外部稿 (4)](../information/root.md)及[锐面 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)；先取 $F_n$ 为严格正高度内盒中的固定有界连续体柱函数。带撇函数亦强收敛。确切地，在 $\pi_n$、$\pi$ 各自的二阶空间以同一份有界连续面柱函数逼近，误差可一同任意小。因 $\xi_n'$ 与 $\xi'$ 的边际分别为 $\pi_n/r_n$ 与 $\pi/r$，误差仍有固定倍上盖，然后对柱函数直接用联合收敛。由此传 (3)，得
$$
       E[Z F\mid \xi,b']=\sqrt{r'/r}\,u_F(\xi').
$$
按单调类可用一般有界内读数。最后的换元式由 $r\,d\nu_o=\pi(db\mid a,o)$ 直接得到。

## 外部支撑

取 $J=E[Z\mid X,b']$。沿[外部稿末节](../information/root.md)论证，需说明为何外加 $b'$ 后仍可逐项传递。

* 对正、负高度柱函数 $F,G$，格上给定 $\xi_n,b'_n$ 后负侧预测仍为 $E[G_n\mid\xi_n]$。将已用恒等式另乘 $k(b'_n)$，按强收敛传递，得 $J$ 只读完整正侧和 $b'$。极限中给定正侧后 $b'$ 与负侧独立，因 $o$ 可由正侧读取。
* 对小立方的内外柱函数 $F,G$，在格上将 $J_n G_n k(b'_n)$ 先就 $b'_n$ 积分。所得只读立方外部，因为 $o_n$ 在外。故[锐面 (6)](../../20261211-tangent-uniqueness/fk/sharp.md)可用，固定报告强度先传到极限，再送到无噪声迹，得到 $E[ZGF k(b')]=E[ZG k(b')E(F\mid X_{\partial Q_{d_1}})]$。给定立方外部时 $b'$ 与内部独立，因 $o$ 可由外部读取。于是 $J$ 只读立方外和 $b'$。
* 按原稿写 $\mathcal E_+$ 为更小半盒外正侧，$D$ 为 $P$ 上的中间方片。给定完整正侧和 $b'$ 后，立方外的负侧 $C_-$ 仍服从给定 $\xi$ 的条件律。此律与给定 $P\setminus D$ 记录后的条件律等价。用后一律积分去掉 $C_-$，得 $J$ 只读 $\mathcal E_+,b'$。

所有空间均由可数实坐标生成，取条件核的标准 Borel 版本即可。将 $b'$ 写成 $b_\zeta(o)$，$o$ 可由 $\mathcal E_+$ 读取。因给定 $\xi,\zeta$ 后 $X$ 的条件律仍为给定 $\xi$ 的原律，将 $J$ 取成 $J_\zeta$ 即证 (1)。这一步并未要求微观抽样使用的随机数本身连续传递。
