# 三边伸长与弱实场的远端梯度序

沿用[二次主项](weak.md)中的原格 $R,b,\rho,F$ 及所列输入。另用 [t13t 共面连接矩 (2)][plane]、[分离解析性][kernel]、[t13s 远端投影 (1)、(3)][projection] 与 [t13v 固定点组 (4)][point]。下述为这些候选前提下的原格结论。所有点距在本页使用欧氏距离。

## 原格比较

给定 $\lambda>1$，有 $D_0<\infty,\delta>0,\epsilon>0$ 只依赖 $\lambda$ 及模型。若两份带标三元组 $x,y$ 满足
$$
 D=\operatorname{diam}x\ge D_0,\qquad
           |y_i-y_j|\ge\lambda|x_i-x_j|\quad(i,j\le3),
$$
允许重复站，则
$$
               \rho(y)\le(1-\delta)\rho(x).                         \tag{1}
$$
因此在原格取观察站 $o$ 与有限正场 $h$，支撑到 $o$ 距离至少 $D_0$。把这些站按任意映射 $T$ 送至原格，使每个点距至少增至 $\lambda$ 倍。$T_*h$ 保留每站原剂量。若 $F(h)\le\epsilon$，有
$$
   \boxed{\quad b_{To}(T_*h)\ge b_o(h)^{1-\delta/2}.\quad}          \tag{2}
$$
此处 $b_o(h)$ 是场下 $o$ 到无穷远的磁梯度，仍以零场二点为单位。无需控制映后场的首根，更不要求 $b_o(h)$ 有统一正下界。事实上 (1) 逐项给 $R_{To}(T_*h)\le (1-\delta) R_o(h)$，对映后场用[二次上盖](weak.md)，对映前场选 $\epsilon$ 小使同稿 (1) 的系数至少为 $1-\delta/2$，即得 (2)。

## 切线上的三边序

取任一实际磁切线 $X$，允许换单位。互异三点上按[固定点组 (4)][point]写
$$
          \rho_X(x)=-B_{3,X}(x)
          =\lim_{M\to\infty}
             \frac{-\kappa_{4,X}(x_1,x_2,x_3,Me)}{K_X(M)}             \tag{3}
$$
其中 $e$ 为任一单位方向，$K_X$ 为径向二点。误差在分离紧集上为 $O(M^{-\gamma})$，由[远端投影 (3)][projection]与二点的[对数斜率界][spectrum]。三点可放在同一平面内。$\rho_X$ 只依赖三条边，且每条边共同非减的两组三角形满足 $\rho_X(y)\le\rho_X(x)$。

先看非退化三角形。把三边长度线性插值，仍有严格三角不等式，因此可取光滑且有界的同平面运动 $x_i(t)$。在平面内再放远标 $(M+ct)e$，取常数 $c>1+\max_{i,t}|x_i'(t)|$。三条远边长度导数一致趋于 $c-e\cdot x_i'(t)>0$。对四点用[共面展开 (2)][plane]，再除以 $K_X(M)$ 并送远。因 $K_X(M+c)/K_X(M)\to1$，得所需序。退化三角形的每条边同时加同一小正数后取极限即可。

尤其对每份互异三点，函数 $u\mapsto\rho_X(ux)$ 在 $u>0$ **严格递减**。只需证实解析，因为[全几何估计 (2)](../growth.md)传递给 $\rho_X(ux)\asymp K_X(u\operatorname{diam}x)>0$，在无穷远趋零。固定 $u_0>0$，用 (3) 中 $M=2^n$ 的比值作逼近。四个标记的任意所需磁矩在 $u_0$ 的固定复邻域都有统一模上盖，理由是[分离核稿][kernel]的证明可原样使用固定小壳。选三个线性独立方向，分别将三个近标的投影两两隔开且与 $e$ 不垂直。远标在每一方向均有足够间隙，全部壳半径可取固定小常数。逐间隙的半群界只含壳代表的一致上盖，联合 Chebyshev 展开所需基和半径亦不随 $M$ 变。取更小复邻域去平滑并限制到 $ux$ 即足够。故比值的复界为 $C 2^{pn}$，其中有限 $p$ 来自[滑动幂][spectrum]。相邻逼近之差在固定实小段为 $O(2^{-\gamma n})$。在以上实段为直径的上下半圆内用两常数定理，缩到实段中心附近使圆弧调和测度小于 $\gamma/(2(p+\gamma))$，则相邻差为 $O(2^{-\gamma n/2})$，得到所需解析性。

## 从分离三点到碰撞

反设 (1) 不成立，取 $D\to\infty$ 使 $\rho(y)/\rho(x)$ 的下极限至少为一。由[全几何估计 (2)](../growth.md)和滑动幂，$\operatorname{diam}y/D$ 一致有界。两组各自平移使第一站在原点，除以 $D$ 取极限 $x',y'$，按 $G(0,\lfloor D\rfloor e_1)$ 归一二点并同时抽取实际切线 $X$。互异极限时 $\rho$ 除以同一二点收敛到 (3)，由[固定点组][point]。若两站碰撞，极限值为 $2K_X(s)$，$s$ 为极限直径。确实，若 $a,b$ 为近对，$w$ 是第三站，$d=1\vee|a-b|=o(D)$，将
$$
 -\kappa_4(a,b,w,z)=G(a,w)G(b,z)+G(b,w)G(a,z)
                      -\operatorname{Cov}(\sigma_a\sigma_b,\sigma_w\sigma_z)
$$
除以 $G(0,z)$ 再送远。最后一项由[偶块估计 (1)][projection]及[全尺度泡界][bubble]至多为 $C(d/D)^\gamma G(0,\lfloor D\rfloor e_1)$。重复站时该项为零。同一估计传给切线后也证明了 $2K_X(s)$ 是边长趋向碰撞时的连续延拓。

故切线上的三边序延至带重复点的情形，严格伸缩亦然，因为 $K_X(\lambda s)\le K_X(s)/\lambda$，见[径向谱表示][spectrum]。现在
$$
              \rho_X(y')\le\rho_X(\lambda x')<\rho_X(x')
$$
即矛盾。

## 固定光滑正场

在实际切线上令 $Y=X(k\,\cdot)$，$k>1$，保留原磁单位。写 $b_X(h;\cdot)$ 为[远端磁荷梯度 (4)][charge]的密度。对 $F_X(h)<\epsilon$ 的非负光滑紧支 $h$，有几乎处处
$$
      b_Y(h;x)\ge b_X(h;x)^{1-\delta/2}\ge b_X(h;x),               \tag{4}
$$
取 (1) 的 $\lambda\in(1,k)$。一种直接证明是将[二次主项](weak.md)的两侧分别传至 $X,Y$。固定观察点 $x$，原格二次项按格胞积分离散化后趋于
$$
         R_X(h;x)=\tfrac12\iint h(y)h(w)\rho_X(x,y,w)\,dy\,dw,
$$
因为 (3) 在分离紧集收敛，奇异部分由 $C(1+|x-y|^{-2\beta})$ 支配，$\beta<3/4$ 来自滑动幂。故将 $b$ 的上下盖写成指数，用非负光滑测试积分，再按[远端磁荷 (3)][charge]传递，即得几乎处处的相应上下盖。这里按格胞取值时，$x,y$ 的距离大于两倍格胞直径可用二点上盖，小于此距离直接用单位换算后的格上对角上盖。首根用固定窗整函数收敛传递。最后 $\rho_Y(x,y,w)=\rho_X(kx,ky,kw)$，在 (1) 中用 $k$ 倍后取整的分离点列得所需严格系数。

(4) 在非零 $h$ 处为严格序。这里没有把 $Y$ 按方差重新归一。在[硬钉判据 (1)](../polar/order.md)中磁单位可以消去，但需要覆盖全部剂量，故尚不能据此得到 C。

[plane]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[projection]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[spectrum]: ../../20261211-tangent-uniqueness/rigidity/inverse.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
