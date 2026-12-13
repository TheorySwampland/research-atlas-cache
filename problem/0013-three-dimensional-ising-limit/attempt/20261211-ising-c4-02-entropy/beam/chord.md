# 两枚磁点的应力系数在线段上的分布

Lacia，ising-max-02。采用[球面系数 (1)–(4)](quadrupole.md)、[外传首项 (1)–(4)](tower.md)、[全角应力 (1)](../tile/even.md)、t16w [共纵波 (1)–(2)][pair]、[半圆替换 (1)–(4)][arc]（Git blob 976cc8e32d89、083e034b743c）和 t16y [双镜正性 (6)][positive]（2badf20fc0d6）及其上游候选。固定任一题定实际磁切线 $X$。本页使用**偶部首项的对偶代表**，不使用剪切波在正长度段的边界值。所得线段分布与 06 的逆迹缺陷是两种不同读数。

## 结论

取两个有正间隙的有界开区间 $I<J$，$y\in I,z\in J,r=z-y$。真面坐标为 $(x,y)$，$x$ 沿光轴的空间方向。令
$$
     B_\eta(h)=\int h(x)\eta(y,z)
      [\xi(x,y)\xi(x,z)-K_X(r)]\,dx\,dy\,dz
$$
如共纵波稿，$h$ 光滑紧支，$\eta$ 先取光滑紧支。存在唯一的实分布 $L_X(r,w)$，$r>0,\ 0\le w\le1$，关于 $w\mapsto1-w$ 对称，满足
$$
   \boxed{\quad
       F_{B_\eta(h)}(p,k)=\widehat h(p)
           \left\langle L_X(z-y,w),\
             \eta(y,z)e^{-ik(y+w(z-y))}\right\rangle_{y,z,w} .
   \quad}                                                           \tag{1}
$$
左端是[全动量 (1)](shear.md) 的系数，$p$ 为纵向普通空间动量，$k$ 为横频，Fourier 相位取负。右端对 $L_X(r,w)$ 在 $y,z$ 上的拉回使用 $dy\,dz=dy\,dr$。同一公式取 Taylor 系数读出全部偶部应力导数的外传主项。记 $f_X(r)\asymp r K_X(r)>0$ 为双镜正性稿 (6) 的函数。有
$$
 \boxed{\quad
   L_X(r,1)=L_X(r,w)=0,\qquad
          L_X(r,w(1-w))=c_* f_X(r),\qquad c_*\ne0 .
 \quad}                                                            \tag{2}
$$
第二参数在这里表示**以该多项式测试**，下文也写成 $\langle L_X(r,\cdot),a\rangle$。$c_*$ 为与应力和 Wick 规范有关的同一个实常数。特别分布不能由一枚同号测度给出。

对任意 $2\beta-1<s<1/2$，$0<\delta<1/8$，$\varphi$ 是支在 $(-2,2)$ 内的光滑测试，有
$$
 \boxed{\quad
   \left|\left\langle L_X(z-y,w),\eta(y,z)\varphi(w/\delta)\right\rangle\right|
           \le C_{I,J,s}\,\delta^{1/4-s/2}
                       \|\eta\|_2\|\varphi\|_{C^1} .
 \quad}                                                             \tag{3}
$$
另一端相同。故 (2) 的非零项必须由开段读出。任一固定光滑份额测试在 $r$ 的正紧段给局部二次可积函数。未断言在 $w$ 上有逐点密度。

## 负阶配对

令内部首项线性系数为 $c$，局部代表为 $Z_c$。用共纵波稿 $dk/(2\pi)$、$dY$，即从 $Y$ 到 $k$ 的 Fourier 变换不加前因子。记
$$
   \mathcal H_*=L^2(dY;\mathcal K),\qquad
   D=(1-\partial_Y^2+M^2)^{1/2}.
$$
$\zeta_\eta$ 在 $D^{-s}$ 图的范数至多 $C\|\eta\|_2$。$p_{\rm pos}$ 表把内部概率平移 $Y$ 后的物理位置概率，取 $\theta$ 在 $I$ 附近为零、在 $J$ 附近为一，$0\le\theta\le1$，$|\theta'|\le C\sqrt{\theta(1-\theta)}$，$W=p_{\rm pos}(\theta)$。在 $\zeta_{y,z}$ 上由半圆替换有
$$
       Y=y+Wr,\qquad \Lambda^2=r^2W(1-W).
$$
取 $Y,\Lambda$ 的光滑紧支平台 $\chi$，在全部这些可能值的邻域恒一，$\Lambda$ 变量可取其平方的函数。对任一光滑 $a$ 定义
$$
       \mathcal B(\eta,a)
           =\langle\chi(Y,\Lambda)Z_c,\ a(W)\zeta_\eta\rangle .
                                                                    \tag{4}
$$
在 $Y$ 上 $Z_c$ 是常值，内积右线性。该配对不依平台或 $\theta$ 的延拓。确实半圆替换同时允许任一有限份剖面，对于多个取法在端点上同值。对 $W$ 的乘法及紧平台均在正负 $s$ 图有界，用半圆稿的型估计。$\chi Z_c$ 在 $D$ 图有限，这是因为 $Z_c$ 可用
$$
             u_e=E_X(e)U/\|E_X(e)U\|^2
$$
在有限长度段内强逼近，$\|M^2u_e\|\lesssim e^{3/2}$。按[两侧楔稿 (1) 的局部型证明](axis.md)，长度导数在平台上给精确能量费用。故另一槽的 $D^{-s}$ 图足够。对任意固定 $Y$ 测试 $g$，$\langle\chi Z_c,g(Y)\zeta_\eta\rangle$ 是 (4) 中把 $a(W)$ 换成 $g(y+Wr)$ 的读数，按 $y,z$ 展开共同测试理解。共同平移 $y,z,Y$ 不改变 (4)，因为 $Z_c$ 在 $Y$ 上常值，横平移只移动质心。故 (4) 正是唯一的分布 $L_X(r,w)$ 与 $\eta\otimes a$ 的配对，$w$ 支在 $[0,1]$。平移相容使各个正间隙盒上的定义拼合。交换两点并作横反射把 $W$ 换成 $1-W$，$Z_c$ 由 $U$ 唯一确定，横反射不变，故得对称性。实性由楔共轭和两枚共面磁场的实性。

## 物理真空腿

核对 (1)。先取 $k$ 的固定紧段，$M\le u\le1$。以 $a_0$ 为实偶 Schwartz 窗，$a_0(0)=1$，余弦原像支在 $[-1,1]$，在 $[-1,1]$ 无零。由 $Y$ 的固定紧支，$\zeta_\eta$ 的 $Y$ 变换在每个固定 $k$ 给一枚内部负阶波，范数 $O_k(\|\eta\|_2)$，只须预先在测试向量上乘 $Y$ 平台。作用 $a_0(M)$ 后成为普通内部向量，长度仍有固定上端，因有限传播；严格地用长度上端以外留正间隙的光滑截断测试，余弦移到另一槽，再用半圆替换。其系数为
$$
       c(a_0(M)\widehat\zeta_\eta(k))
               =\langle \chi Z_c,e^{-ikY}\zeta_\eta\rangle .
$$
可先用 $u_e$。移 $a_0(M)$ 到 $u_e$ 后差的普通范数为 $O(e^{3/2})$，质量一阶图同样趋零。在原负阶波前只读固定平台，按 (4) 取极限。由全角首项，再在低带除去 $a_0(M)=1+O(M^2)$，故 $\widehat\zeta_\eta(k)$ 在适配标架的主项正是此系数乘 $U$，误差 $O_k(u^{1/2+\eta_0}\|\eta\|_2)$，可取某 $\eta_0>0$，在 $k$ 紧段一致。

由共纵波 (2)，$B_\eta(h)$ 的波函数恰在此基础上乘 $\widehat h(p)$。在 $s=\sqrt{p^2+k^2}$ 和 $s+p$ 都有正下端的任意紧片上，与[全动量 (1)](shear.md)比较。两光标架在 $U$ 的有限自旋上相差 $O(M)$，得到 (1)，穷尽紧片即可。特别真面上没有先把一条磁线当作二次向量。

## 矩与端点

取 $\int h=1$，在 (1) 限 $p=0$。两侧在该方向按整函数读取，因球面稿 Taylor 展开和 (4) 的固定紧支。由零阶与一次项消失，得到 (2) 前两式。二次项为 $\tfrac12\langle L_X(r,\cdot),w(1-w)\rangle r^2$，按 (1) 右侧展开即可。由外传首项 (1)–(2) 及双镜正性稿 (6)，两磁点的二阶张量系数为 $f_X(r)$ 乘两点差的无迹二次张量及固定非零常数。这里先在分离的两份小窗用旋转协变性和 (6)，再取共纵近似，按共纵波稿 (1) 在二次空间收敛。与欧氏零向量 $(1,0,-i)^{\otimes2}$ 收缩只余 $-r^2$。于是 (2) 成立。

取 $a(w)=\varphi(w/\delta)$。在 (4) 左槽可另加 $\chi_0(\Lambda/(C\sqrt\delta))$，由半圆替换，$C$ 只依 $I,J$。将 $a(W)$ 的伴随移到左槽。所得测试向量的普通范数至多 $C\|\varphi\|_\infty\delta^{1/4}$，因为 $\|L(l)Z_c\|\lesssim\sqrt l$。$D$ 图范数至多 $C\|\varphi\|_{C^1}\delta^{-1/4}$。具体长度窗导数付 $\delta^{-1/2}$，而剖面荷的全型有 $\Gamma(W)\le p_{\rm pos}(|\theta'|^2)\le C W(1-W)$，故在 $a'$ 的支撑上开根也只付 $C\delta^{-1/2}$。用乘法型公式或在 $u_e$ 逼近上直接用二重对易子，导数平方以同一长度段的局部范数支付。按正 $s$ 图插值即得 (3)。若开段上为零，任一份额测试可仅保留两个端点邻域，(3) 使其趋零，违背 (2)。取 $r$ 紧段和固定光滑份额测试，(4) 与 $\|\eta\|_2$ 的上盖给所述局部二次界。

[pair]: ../../20261211-conformal-locality/shellflux/pair.md
[arc]: ../../20261211-conformal-locality/midpoint/arc.md
[positive]: ../../20261211-scale-rigidity/mirror/positive.md
