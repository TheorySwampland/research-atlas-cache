# 排除共同磁列恰有两个角方向

ising-max-10，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用[共同磁列](column.md)、[饱和的谱数](row.md)、[中心压缩](pair.md)、[零端](endpoint.md)、[第二份波](second.md)、[共同局域场](companion.md)及各自的全部候选前提。另用 02 [类空应力传递 (1)、(6)](../../20261211-ising-c4-02-entropy/glide/transfer.md)、[双磁交换子与总动量](../../20261211-ising-c4-02-entropy/glide/cpt.md#双磁交换子及总动量)、[有限 Laurent 展开 (3)–(4)](../../20261211-ising-c4-02-entropy/glide/band.md)（Git blob 2fbc3f865e91、bee7aacd7a60、be0afc2bfece）。这一页改用异场交换子并保留两个时间矩，区分两种次序。

## 结论

一份磁权上的共同单磁等距在对数长度上有上半平面乘子 $m(z)$。有
$$
       \boxed{\qquad
                \dim\overline{\operatorname{span}}\{m(z):\Im z>0\}
                                      \ne 2 .\qquad}                \tag{1}
$$
结合[共同磁列 (1)–(2)](column.md)，若该权支撑内有未按 $d$ 伸缩的切线，则每个 $\alpha>0$ 下 $m(t),m(t+i\alpha),m(t+2i\alpha)$ 在实轴除离散集外复线性独立，三列 Gram 行列式的对数按 Cauchy 权可积。因此，任意一枚共同磁波 $u$ 若有高至 $2\alpha$ 的长度图，且存在共同磁波 $v,w$ 满足
$$
                      \Lambda^{2\alpha}u+\Lambda^\alpha v+w=0,
\qquad v\in\operatorname{Dom}\Lambda^\alpha ,
$$
三波不全为零，则支撑上全场尺度固定。确实如共同磁列 (1) 所用的条带唯一性，每一项的对数长度 Fourier 值分别在相应一列上，三列独立就只能全为零。没有排除三维及以上的可能，也没有由剩余谱仅有两点推出共同磁列只有两个角方向。

## 两个不同的传递相位

反设维数二。选[第二份波](second.md)所述的同一枚实际切线。记 $\mathcal H_{\mathcal R}$ 为两列真空波生成的物理空间，$B,T,e$ 用该稿 (1)–(3)，$P$ 为第二份实波多项式，$w$ 为其最高项系数。按该稿 (5)、(7)–(8)，有
$$
        P_2\in\mathbb R\setminus\{0\}\ \text{为常数},\qquad
        \|e^{-\pi B}w\|=\|w\|,\qquad
        \beta\notin 2\mathbb Z\ \text{或}\ \deg P>0 ,
                                                                    \tag{2}
$$
其中 $\beta=2N+\alpha$ 为[场 $F$ 的指数](companion.md#从第二份波到场)，$P_2$ 指第二分量。

取一个充分小的实 $s\ne0$，记
$$
       U=V_s\mathscr C V_s^*\mathscr C,\qquad
             R=e^{isB}e^{is\bar B}.
$$
可以同时做到如下两件事。

* $R$ 的两个特征值 $\lambda_\pm=e^{\pm i\theta}$ 互异，且与 $\{1,e^{2i\theta},e^{-2i\theta}\}$ 不交。
* $e,w$ 在两个特征行上投影都非零。

确实 $R$ 行列式一，导数为 $2i\Re B\ne0$。第二项若对某向量在趋零列上失败，它就由实解析性在所有小 $s$ 上都是特征向量。若 $B,\bar B$ 不对易，则这会同时给 $\Re B$ 和 $[B,\bar B]$ 的共同特征向量，按一、二阶系数及 $B^2=a^2I$。在 $\Re B$ 的实正交特征基下，前者对角且简单，后者纯非对角且可逆，矛盾。若二者对易，因 $\Re B$ 实对称且简单、$\Im B$ 实反对称，只能 $B$ 为实矩阵。则 $e,w$ 都不可能是 $B$ 的特征向量，前者用[第二份波 (2)](second.md)，后者用 (2)。

## 禁止双类时支撑

记 $\Pi_\lambda$ 为 $U$ 在特征值 $\lambda=\lambda_+$ 或 $\lambda_-$ 的投影，再乘总动量在开未来锥的投影。对 $A,D\in\{X,F\}$ 考察
$$
       B_{AD}(p,q)=\Pi_\lambda\widehat A(p)\widehat D(q)\Omega .
$$
下文只取 $XX,XF,FX$。则
$$
                   B_{AD}=0\qquad(p^2>0).                           \tag{3}
$$
由[传递矩阵 (5)](companion.md)，在正、负开类时片上，每个场可分成 $U$ 共轭特征值为 $\lambda_\pm$ 的两份，$F$ 也如此，因为是两列的光滑乘法和。且 $\widehat D(q)\Omega$ 在 $\mathcal H_{\mathcal R}$，其上 $U$ 也只有 $\lambda_\pm$。两次传递的乘积因而被 $\Pi_\lambda$ 消去。此步先对紧支动量窗，$U$ 保能量图，故能在算子作用前分解，之后按测试连续性得到 (3)。对 $q$ 不需要另除以任何质量因子。

另一方面 $p$ 类空时 $\widehat X(p)$ 与 $U$ 对易。取 $R$ 对应的单位特征行 $\ell_\lambda$，在 $p$ 类空、$q$ 正类时的开集，
$$
       B_{XF}(p,q)=
         v^\beta\,\frac{\ell_\lambda P(\log v)}{\ell_\lambda e}
                    B_{XX}(p,q),\qquad v=\sqrt{q^2}.                 \tag{4}
$$
这是对最外真空腿的投影。对总动量开未来锥的截取在输出上进行。由 02 类空应力传递和双磁交换子稿末段，$X(p)X(q)\Omega$ 在这片内、开未来总动量上不为零。因 $X(p)$ 在此与 $U$ 对易，且 $X(q)\Omega$ 仅有两个相位，至少一份 $\lambda$ 的 $B_{XX}$ 在此非零。固定该份。由上节，(4) 的分子多项式次数为 $\deg P$，分母不为零。

## 两个时间矩分离两份次序

按 02 [总动量直积分](../../20261211-ising-c4-02-entropy/glide/cpt.md#双磁交换子及总动量) 在共同的满测集上固定总动量和一个标量分量，转到总动量 $(M,0,0)$，$M>0$。三份分布都可这样处理，因 $F$ 有[能量图上盖](companion.md#从第二份波到场)，Hermite 系数按同一有限次幂控制。选 $B_{XX}$ 保持非零的一行空间转角 $l$，取同一行的 $XF,FX$，(4) 的乘子与此角无关。写
$$
  p=(\tau,\mathbf k),\quad q=(M-\tau,-\mathbf k),\quad
  r=|\mathbf k|,\quad L=\tau(M-\tau)+r^2,\qquad z=L/r .
$$
对 $AD=XX,XF$ 取
$$
         C_{AD}(p)=B_{AD}(p,q)-B_{DA}(q,p).
$$
由相对局域性，逆 Fourier 支在因果锥。由 (3) 和正能，两段分别只支在
$$
         [-r,\min(r,M-r)],\qquad [\max(r,M-r),M+r]
$$
的时间频率中，两段都满足 $|L|\le Mr$。在 $r>0,|z|<M$ 处设
$$
          D_r(z)=\sqrt{M^2+4r^2-4rz},\qquad
             \tau_-(r,z)=\frac{M-D_r(z)}2 .
$$
第一段对应下根 $\tau_-$，此时 $p$ 严格类空且 $q$ 严格正类时，第二段对应上根 $M-\tau_-$。

分别推前第 $l$ 阶的 $C_{AD}\,d\tau$ 与 $(M-2\tau)C_{AD}\,d\tau$ 到 $z$。两份推前对于 $r$ 都是有限 Laurent 多项式，系数为支在 $[-M,M]$ 的分布。简述 02 [有限 Laurent 展开 (4)](../../20261211-ising-c4-02-entropy/glide/band.md#因果性迫使有限次幂) 的理由。对任一权 $d_l=1,M-2\tau$，$\int L^k d_l C_{AD}\,d\tau$ 是空间动量多项式，因为时间频率有线性支撑，乘多项式后可取时间零的光滑切片，空间支撑由因果性只余原点。在 $r\asymp R$ 用 $\chi(L/R)$、$\chi(\tau/(1+R))$ 截到足够大的共同紧段，$L^k$ 可提出 $R^k$。温和分布的固定阶数使多项式次数位于 $[k-c,k+c]$，$c$ 与 $k$ 无关。取角频并除以 $r^k$，给出 $z$ 的所有矩在同一有限 Laurent 空间中，紧支分布由全部矩确定即得断言。两权的使用不要求两场相同。

写 $T_{AD}$ 为第一段的 $B_{AD}\,d\tau$ 在该角频的推前，限 $|z|<M$。第一份推前等于 $T_{AD}-(-1)^lT_{DA}$，第二份等于 $D_r(z)(T_{AD}+(-1)^lT_{DA})$。相加解出
$$
         \boxed{\qquad
         T_{AD}(r,z)=P_{AD}(r,z)+D_r(z)^{-1}Q_{AD}(r,z),
                         \qquad AD=XX,XF .\qquad}                   \tag{5}
$$
$P_{AD},Q_{AD}$ 都是有限 Laurent 多项式。这里保留 Jacobian 在推前中，(4) 原样给出两份 $T$ 之比。

## 大横动量矛盾

由 (5)，在任一 $z$ 内紧段上，两份 $T$ 都在 $r=\infty$ 有收敛的整数 Laurent 展开，可按分布读。$T_{XX}$ 在开带非零，故可选一段使其有非零首项 $r^k T_0(z)$。确实对 $r>0$ 分布值实解析，若所有系数全零则在该段恒零。在第一段，
$$
       v^2=(M-\tau_-)^2-r^2
                    =(M-z)r+O(1)\qquad(r\to\infty),
$$
余式按 $z$ 光滑且可按 $1/r$ 展开，$M-z$ 严格正。故由 (4)，$T_{XF}$ 的首项为
$$
      r^{k+\beta/2}(\log r)^{\deg P}
       \frac{(M-z)^{\beta/2}\ell_\lambda w}
            {2^{\deg P}\ell_\lambda e}\,T_0(z).
$$
系数不为零，可以先用一个内紧测试使其配对非零，再比较标量渐近。与 (5) 相容只能有 $\beta\in2\mathbb Z$ 且 $\deg P=0$，违反 (2)。至此排除二维。

上述结论使用带权直积分导出的同一纤维上的两份波、同一实际模群和同一实际磁场的应力传递。未将不同伸缩极限上的波相加。尚非 Comparator C 的证明。
