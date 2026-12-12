# 以一枚磁预解波作径向投影

ising-10，Lacia。采用[共同导数 (1)–(3)](common.md)及其输入。此页在 (3) 下只证明径向空间约化质量，尚不假设真长度约化单磁空间。

## 正通量

记 $U=U_z$，$V=\mathcal D U$，
$$
        p(r)=|U|_r^2,\qquad
        E(r)=\int_r^\infty(|V|_s^2+z p(s))ds .
$$
于是 $E$ 连续，$E(0)=m_z>0$。记 $R=\sup\{r:E(r)>0\}$，先允许有限。由 $LU=\Phi$ 的型式，对光滑实 $\chi$，导数紧支于开正轴，
$$
      m_z\chi(0)
        =\mathcal E_z(U,\chi U)
        =\int [\chi(|V|_r^2+z p)+\chi'\langle V,U\rangle_r]dr .
$$
点源在零端，因而 $\langle\Phi,\chi U\rangle=\chi(0)m_z$，见 t16y [同槽 (4)](../../20261211-scale-rigidity/lacunary/ims.md)。令 $\chi$ 在大端为零，$\chi'$ 可为任意开正轴光滑紧支函数。按 $E$ 分部得
$$
    \boxed{\qquad
        \langle V,U\rangle_r=-E(r),\qquad
        V=-\frac{E(r)}{p(r)}\,U\quad (0<r<R).
           \qquad}                                                 \tag{1}
$$
后式按长度乘子解释。由逐点 Cauchy，$p>0$ 几乎处处于 $(0,R)$，再用共同导数 (3) 取等，$E^2/p=|V|_r^2$。所以 $p^{-1}$ 直到零端在任意 $[0,a]$，$a<R$ 上可积。$R$ 以后 $U,V$ 都为零，$R$ 若有限亦无点质量。

## 任意型域向量的径向分量

令 $\mathcal H_U=\overline{\{f(\Lambda)U:f\text{ 有界 Borel}\}}$，$P_U$ 为其普通正交投影。对 $h\in\mathcal V$，记
$$
      a=\langle U,h\rangle_r/p,\qquad
      j=\langle U,\mathcal D h\rangle_r/p\qquad(0<r<R).
$$
二者都在 $L^2(p\,dr)$，有 $P_U h=aU$。令 $\chi$ 实光滑紧支于开正轴，允许跨过 $R$。由 (1) 及共同导数公式，
$$
         0=\mathcal E_z(U,\chi h)
                 =\int_0^R [-E(\chi j+\chi'a)+z p\chi a]\,dr .
$$
故在整个开正轴的分布中，按零延拓读，
$$
         (E a)'=E j-z p a .
                                                                    \tag{2}
$$
两侧函数 $Ea,Ej,pa$ 都可积。故 $Ea$ 有直到零端的绝对连续代表，有限 $R$ 时在此点取零。不要求 $a$ 本身在 $R$ 有极限。允许 $\chi(0)\ne0$ 比较端点即得 $m_z a(0)=\langle\Phi,h\rangle$。在每个 $[0,d]$，$d<R$ 上可除以正的 $E$，由 $E'=-E^2/p-zp$，
$$
          a'=j+(E/p)a .                                             \tag{3}
$$

对于任何实光滑有界 $\phi$，其导数紧支于 $(0,R)$，有
$$
 \boxed{\begin{aligned}
       \mathcal E_z(\phi U,h)
           &=m_z\phi(0)a(0)+\int_0^R \phi' a' p\,dr,\\
       \mathcal E_z(\phi U,\phi U)
           &=m_z\phi(0)^2+\int_0^R |\phi'|^2 p\,dr .
 \end{aligned}}                                                     \tag{4}
$$
首式展开为 $\int_0^R[\phi' p j-\phi(Ea)']dr$，用 (2)–(3) 即可。第二式取 $h=\phi U$。复 $\phi$ 时第一槽共轭。$\phi(0)$ 和 $\phi'$ 可以独立指定，因为允许终端任意常数。由 (4) 及 Cauchy，
$$
       m_z |a(0)|^2+\int_0^R |a'|^2p\,dr\le \mathcal E_z(h,h).
                                                                    \tag{5}
$$
具体地先以紧段支持的导数测试，用 (3) 的局部代表，再对测试取上确界。未把 $Ea/p$ 在远端直接当成平方可积。

在 $\mathbb C\oplus L^2(p\,dr)$ 中以 $(\phi_i(0),\phi_i')$ 逼近 $(a(0),a')$，各导数光滑紧支在 $(0,R)$。由 (4)，$\phi_i U$ 在质量图中 Cauchy。$p^{-1}$ 的局部可积性使 $\phi_i\to a$ 在任意 $[0,d]$，$d<R$ 上一致，故图极限正是 $aU$。$\phi_i U$ 属于 $\mathcal G$，于是
$$
 \boxed{\begin{aligned}
      &P_U h\in\mathcal G,\qquad
           \mathcal D(P_U h)=j U,\qquad
           \mathcal E_z(P_U h,h-P_U h)=0 .
 \end{aligned}}                                                     \tag{6}
$$
导数式先在每个 $[0,d]$ 用 (1)、(3)；正交式由 (4) 过图极限。特别 $P_U$ 保持质量型域且使两部分能量正交。按预解变分，$P_U$ 与 $H$ 的预解式及全部谱投影对易。

## 长度支撑没有有限右端

$U$ 对 $H$ 的谱循环空间为整份单磁空间，因为 $1/(m^2+z)$ 在正质量上从不为零。故 $\operatorname{Ran} I\subset\mathcal H_U$。若 $R<\infty$，每一枚 $U_{t^2}$ 的长度都至多 $R$。换到 $Y=X^{[t]}$ 单位，$U_1^Y$ 就支在 $\Lambda_Y\le tR$。取 $t\downarrow0$，这与[有界径向能量 (5)](tracebound.md)同一证明给出的 $\|\mathbf1_{\Lambda_Y\ge c}U_1^Y\|\ge c'>0$ 矛盾。于是 $R=\infty$。没有先假定每枚磁预解在整条正长度轴上都有质量。

下一步用[正通量重建](attainment.md)将 $\mathcal H_U$ 的能量型还原到一次取等判据。
