# 变宽角缝两边的乘积检验提升

固定任一实际切线。采用本端[条件乘积分解 (3)–(9)](split.md)、[中间因子 (1)–(2)](factor.md)、[远距稿 (4)](decay.md)的全部候选前提。特别使用 t16v [任意实场赔率 (3)][odds]、[片迹比较][plane]及[开壳分隔][shell]。等宽圆盘的多层壳亦可参照 12 端的 cone/collar (3)、(6)。本稿作径向变宽并保留整个交换子。只需一边在稍大代数上的真空态逼近，另一边可取任意子代数。这里不主张任一指定中间因子的真空 Schmidt 尾。

## 接口

零面以 $\mathbf x$ 为坐标。设 $0<r<R$，$0<\gamma<1/10$。内侧 $U$ 是 $r<|\mathbf x|<R$ 的一个扇形，或有界数目的这样的片的并。角宽可变。记
$$
     s(\mathbf x)=\operatorname{dist}(\mathbf x,\overline U),
       \quad h(\mathbf x)=\gamma(r+|\mathbf x|)/1000,\qquad
      U_k=\{s<k h\},\qquad
           H=\gamma^{-1}(1+\log(R/r)).
$$
$\mathcal M(O)$ 指真面局域代数。取 $\mathcal A\subset\mathcal M(U_2)$，$\mathcal B\subset\mathcal M(U_{40})'$。例如两片间在半径 $\rho$ 留宽 $\gamma\rho$ 的缝，$U$ 在缝的一边，$\mathcal B$ 为另一侧的任意有界乘法或有缓冲的局域操作。$U_{40}$ 是所需的稍大单侧。侧别可互换。给定单位向量 $z$，$\omega_z(B)=\langle z,Bz\rangle$，$\omega$ 为真空态。设
$$
  \begin{aligned}
   \|\omega_z-\omega\|_{\mathcal M(U_{40})_*}&\le\delta,\\
   |(\omega_z-\omega)(AB)|&\le\epsilon\|A\|\|B\|
                              \qquad(A\in\mathcal A,\ B\in\mathcal B).
  \end{aligned}
$$
则对任意固定 $k>0$ 及整数 $n\ge1$，
$$
  \boxed{\quad
  \|\omega_z-\omega\|_{(\mathcal A\vee\mathcal B)_*}
           \le C n(\epsilon+\sqrt\delta)
                         +C_k e^{C_k H} n^{-k} .
  \quad}                                                            \tag{1}
$$
常数对实际切线一致，另依赖允许的片数。$z$ 范数有一共同上盖时将真空项改为 $\|z\|^2\omega$，结论仍有同样形式，常数可依赖此上盖。若略增宽的一侧只能用小菱形生成的代数，沿用 07 [割缝][seam]对缓冲内更新的局域实现。也可直接把下文用的全部乘法与一次内片更新所在代数作为前提。

例如 $r=L(\log L)^{-b},R=L(\log L)^b,\gamma=c(\log L)^{-a}$，$0<a<1$，$b,c>0$ 固定，则 $H=o(\log L)$。若 $\epsilon+\sqrt\delta=O(L^{-d})$，则 (1) 左边为 $O_{d'}(L^{-d'})$，任意 $0<d'<d$ 均可。先取 $n=\lceil L^\eta\rceil$，$0<\eta<d-d'$，再取 $k>d'/\eta$。一般可用 $n=\lceil\exp(2 C_k H/k)\,t^{1/k}\rceil$，$t\ge1$。若误差另带调制频率的负幂，在 $L$ 不超过调制频率的某固定次幂时，合并为较小的 $d$ 即可。

## 真空的预对偶核

记 $\mathcal B_0=\mathcal M(U_{40})'$。对双线性型 $\omega(AB)$，取值于 $\mathcal A,\mathcal B_0$，下文证明有正规乘积泛函之和
$$
       \omega(AB)=\sum_{j\ge1}\alpha_j(A)\beta_j(B),\qquad
     \sum_{j>n}\|\alpha_j\|\|\beta_j\|
                           \le C_p e^{C_p H}(1+n)^{-p}              \tag{2}
$$
对每个固定 $p$ 可另选展开。右侧控制的是绝对收敛乘积范数，因而也控制实际生成代数上的正规泛函范数。

在[乘积分解 (3)](split.md)中改取 $u$ 为 $U_2$，$e$ 为 $U_8\setminus U_2$，$f$ 为 $U_{36}\setminus U_{28}$，$v$ 为 $U_{36}$ 外，其余为中带。临界边界可作零面积修改，所取距离函数在正值处几乎处处梯度范数为一，$40h$ 的 Lipschitz 常数小于一，故相等集为零面积。按[中间因子 (2)](factor.md)，$\mathcal B_0$ 只需逐 $f$ 在 $v$ 变量上作矩阵，$\mathcal A$ 只需逐 $e$ 在 $u$ 变量上作矩阵。这里用到 $U_{28}$ 的一次真面更新，参考区域 $U_{36}$，两层均严格留在 $U_{40}$ 内。存在缓冲中带，故双方乘法给空间张量积的忠实正规表示，与中间因子稿的底测度及重数证明相同。

取三维欧氏高度 $t$，取参数 $0\le\lambda\le1$，构造开壳，侧壁由
$$
   s(\mathbf x)=(5+27\lambda)h(\mathbf x)
                               +(1+4\lambda)|t|,\qquad
          |t|\le(2+3\lambda)R
                                                                    \tag{3}
$$
给出，顶底面在 $|t|=(2+3\lambda)R$ 封口。严格地，令
$$
    d_\lambda=\max\{s-(5+27\lambda)h-(1+4\lambda)|t|,
                                  |t|-(2+3\lambda)R\}.
$$
取 $m\ge4$，$\lambda_0=0,\lambda_m=1$，中间 $m-1$ 枚在 $[1/4,3/4]$ 内等距分布，各取
$|d_{\lambda_i}|< c_m(h+|t|)$，$c_m$ 取充分小。每份壳只读开集内部。其零面交界分别在两端缓冲内或内外端之间。因 $s$ 和 $h$ 的 Lipschitz 界，整组几何在半径 $O(R)$ 的球内。随参数增大，两项各自至少下降 $c(h+|t|)/m$，故相邻开壳间距在每点至少 $c'_m(h+|t|)$。所有内端信息在每份中间壳的严格内侧，外端相反。开壳分隔适用，因为对应两个闭侧之间有正厚度开层，亦可对 $d_{\lambda_i}$ 取许多彼此相隔格点尺度的常值层。各层的覆盖数为 $O_{\gamma,m,U}(\ell^{-2})$，$\ell$ 为极细覆盖边长。侧壁沿 $t$ 为 Lipschitz 图，顶盖为平面，交线不增加费用。只在此定性分隔步骤允许常数依赖具体几何。

以下比较在对数上只许 $C_m H$。两相邻完整壳的联合密度对乘积双向有此界。为核计数，按 $\rho\asymp r+|\mathbf x|$ 作二幂分割。在 $|t|\lesssim \gamma\rho$ 的侧壁块，横截距 $\partial U$ 最多 $C_m\gamma\rho$，在该档的边界总长度为 $O(\rho)$，可以 $O_m(1/\gamma)$ 枚直径 $c'_m\gamma\rho$ 的立方覆盖。更高处，令 $|t|\asymp l>\gamma\rho$。在壳上 $l\le C_m\rho$，到边界距离至多 $C_m l$，故直径 $c''_m l$ 的覆盖数为 $O_m(1+\rho/l)$。这一结论也可直接按扇形边界每段在所用倍大圆内的长度界和管邻域面积得出。顶盖用固定个 $R$ 级块。对 $l$ 求和仅为 $O_m(\gamma^{-1})$，再对 $\rho$ 求和给 $O_m(H)$。使用[乘积分解 (4)](split.md)的逐片条件赔率即可。

同一计数控制乘积分解 (4) 的全部比较。内侧 $u$ 需与缓冲外额外记录比较，先在每档按离 $\partial U$ 的深度或 $\gamma\rho$ 中较大者取块，仍只需 $O_m(1/\gamma)$ 个。对无界 $v$ 用有界的另一组作分块。两端半壳 $y,y'$ 及 $t_1,t_1'$ 用参数 $0,1$ 的上、下半壳，在共同 $e$ 或 $f$ 以外与待比较的其它零面记录相隔至少 $c_m(h+|t|)$，故体侧按刚才的计数。两张面在这里实为同一零面。由[乘积稿 (5)–(9)](split.md)逐式有
$$
                 \omega(AB)=E[\Phi_\xi(A)\Psi_\zeta(B)],
         \qquad \xi=(e,y,y'),\quad\zeta=(f,t_1,t_1'),                \tag{4}
$$
其中两个矩阵元除相应分母后的上盖为 $e^{C_m H}$ 乘各自算子范数。读数先按实际边际的几乎处处等价类理解。积分一枚 $L^2$ 系数后给正规泛函，由逐纤维矩阵元和底测度绝对连续性即可。$\xi$、$\zeta$ 与最近的中间壳也有相同分片计数，因其零面缓冲端点在 $8h,28h$。中间参数避开首尾的四分之一，保证与这两段记录的正间距。

在 $\xi$ 到 $\zeta$ 间插入任意固定数目的这些完整中间开壳。端点间条件期望恰是相邻片的条件期望复合。每一份的 Hilbert–Schmidt 范数至多 $e^{C_m H}$，因为联合密度有此上确界。取总共 $m$ 步，逐次用 $s_{a+b-1}(ST)\le s_a(S)s_b(T)$，得整个核的奇异值
$$
                  s_j\le C_m e^{C_m H}(1+j)^{-m/2}.                 \tag{5}
$$
将奇异展开代入 (4)，使用端点 $L^2$ 测试的算子界，取 $m>2p+2$ 即得 (2)。既然为可和的正规乘积展开，它在空间张量积上成立，先验等式只需在简单张量检验。

## 换到真空再截秩

先把 $z$ 在 $\mathcal M(U_{40})$ 上的态换成真空。存在交换子 $\mathcal B_0$ 中收缩 $V$，使
$$
                   \|z-V\Omega\|\le C\sqrt\delta.                  \tag{6}
$$
可用向量态的 Uhlmann 公式。直接说明，真空在这个代数上循环分离，因为内外均含开菱形。标准自然锥中与 $z$ 同态的向量 $\zeta$ 满足 $\|\zeta-\Omega\|^2\le\delta$，用自然锥的 Powers–Størmer 不等式。由 $B\zeta\mapsto Bz$ 的等距性延为交换子中的部分等距 $V$，即得 (6)。非单位情形对同一锥中的 $\|z\|\Omega$ 使用同式。

因此 $\omega_{V\Omega}(AB)=\omega(A V^* B V)$，而 $B\mapsto V^* B V$ 是 $\mathcal B\to\mathcal B_0$ 的正规完全正收缩。于是
$\psi=\omega_{V\Omega}-\omega$ 在 $\mathcal A\bar\otimes\mathcal B$ 有 (2) 的展开，常数至多多付二倍，**不需要** $z$ 本身在某个 I 型因子上有 Schmidt 尾。推广到非单位向量时用 $\|z\|V$ 作实施算子。令 $\psi_n$ 为该展开前 $n$ 项，
$$
 \|\psi-\psi_n\|\le C_p e^{C_p H}n^{-p},\qquad
 \sup_{\|A\|,\|B\|\le1}|\psi_n(AB)|
       \le \epsilon+C\sqrt\delta+C_p e^{C_p H}n^{-p}.                \tag{7}
$$
取前 $n$ 项第一侧泛函张成空间的 Auerbach 基 $\alpha_i$，基向量与对偶基范数均一。写 $\psi_n=\sum_i\alpha_i\otimes\beta_i$。其对偶基依 Hahn–Banach 可延拓到 $\mathcal A_*$ 的单位泛函，即由 $\mathcal A$ 的单位球中某个 $A_i$ 实现。于是 $\beta_i(B)=\psi_n(A_i B)$。由 (7)，
$\|\psi_n\|\le n(\epsilon+C\sqrt\delta+C_p e^{C_p H}n^{-p})$。再用 (6) 和 (7) 取 $p>k+1$ 即得 (1)。

## 复时间圆盘的周长费用

同一计数可把 t16v [整张量解析 (1)–(6)](../../20261211-tangent-uniqueness/harnack/rotation/tensor.md)的三次费用改成一次。具体取两同心圆盘，半径 $a,b=a+20d$，有限族 $C_i\in\mathcal M(D_a),H_i\in\mathcal M(D_b)'$，$A$ 为物理能量。则
$$
 \boxed{\quad
  \sup_{|w|<d}\left|\left[\sum_i
       \langle\Omega,H_i\tau_t(C_i)\Omega\rangle\right]_{t\to w}\right|
       \le e^{C(1+a/d)}\Big\|\sum_i H_i\otimes C_i\Big\|.
 \quad}                                                            \tag{8}
$$
只说明改变的几何。将实平移先吸收进内侧，允许内片半径 $a'=a+d$。在高度 $\eta\in[0,d]$ 的面上取内片及宽 $4d$ 的缓冲，在零面取 $b-2d$ 外的外片及向内宽 $4d$ 的缓冲。置 $R=a+20d$。以内外端的相对高度分别为 $t-\eta,t$，中间层高度为 $t$。三枚完整壳用下表所示侧壁并在顶底加盖，取各自最大值函数在 $c(d+|t-t_0|)$ 内的邻域，$c$ 为充分小的共同常数，$t_0$ 为各自的中心高度。

| 壳 | 侧壁半径 | 盖的相对高度绝对值 |
| --- | --- | --- |
| 内侧 | $a'+2d+|t-\eta|$ | $R$ |
| 中间 | $a+10d+3|t|$ | $3R$ |
| 外侧 | $b-4d+5|t|$ | $5R$ |

如 (3)，这里最大值函数为径向距离减侧壁半径、相对高度绝对值减盖高两者之大。内侧只用向上半壳，外侧只用向下半壳，但分解真空时各自完整的壳要分隔各自平面。不要求两张平面相互分隔另外两壳。内侧壁在中层同高侧壁以内至少 $6d+2|t|$，外侧壁在中层以外至少同样距离。三个盖沿高度分开至少 $R$。故给定中层后两份端资料条件独立，所需正距均可在所用点按 $d+|t-t_0|$ 的共同小倍数计算。比较端面目标与远端时，半壳在 $|t-t_0|\ge d$ 可直接用垂直距离，在更低处用侧壁至缓冲两边的余量。整个外面无界只切有界一端。

于是侧壁在高度档 $h\asymp d+|t-t_0|$ 用 $O(1+a/h)$ 枚 $c'h$ 块，盖用固定枚；各圆盘、缓冲的分割按离边缘深度加 $d$ 计有同样上盖。对 $h$ 从 $d$ 至 $6R$ 作二幂和得到 $O(1+a/d)$。这同时适用于该稿 (3) 的半壳密度及 (6) 的 $p_1,p_2$，因为两处都只在一张面上给定已知资料。沿用其 (4)–(6) 的乘积配对及实轴粘合即得 (8)。此处控制张量算子范数，不能以单个乘积检验误差直接代入。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[plane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[shell]: ../../20261211-tangent-uniqueness/box/markov.md
[seam]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
