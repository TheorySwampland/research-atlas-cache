# 分离格片的联合态在双面空间上的实现

令原格格距趋零，沿一列实际磁场收敛到切线 $X$。用 $\pi$ 表零时面迹律，格上用 $\pi_n$，$\mathcal H=L^2(\pi)$，$\mathcal H_n=L^2(\pi_n)$。使用 t13s 的[格片条件均值 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)及[条件密度 (2)–(4)](../../20261211-tangent-uniqueness/fk/projection.md)。使用 t13v 的[分裂表示 (3)](../../20261211-ising-kac-fold/modular/split.md#扩大两个代数)。强收敛以共同磁场收敛耦合上的二次范数解释，两个副本取独立耦合。

取平面上正距的有界开直角多边形并 $U,V$，后文也允许 $V$ 是有界闭直角多边形并的外部。取格站集合按所在片划入，边界处允许固定格距的取整误差。$\mathcal N_n(U)$ 为[原格平方根表示](plane.md#原格的输入)中该组格站的全部矩阵生成的代数。把 $\mathcal N_n(U)\bar\otimes\mathcal N_n(V)$ 放在两份**独立的整面**空间 $\mathcal H_n\otimes\mathcal H_n$ 上。记 $\omega_n^{UV}$ 为其上的物理联合态，即在简单张量 $a\otimes b$ 上取单份平面中 $\langle\Omega_n,ab\Omega_n\rangle$。$U$ 有界，格上有一个有限矩阵因子，故这份态正规。

## 结论

存在 $\mathcal H_n\otimes\mathcal H_n$ 上的正规态 $\Phi_n$ 延拓 $\omega_n^{UV}$，及 $\mathcal H\otimes\mathcal H$ 上正规态 $\Phi$，满足下述判据。若 $Z_n$ 为范数至多一的任意算子，且对于一切强收敛向量 $\xi_n\to\xi,\eta_n\to\eta$ 有
$$
                 \langle\xi_n,Z_n\eta_n\rangle
                         \longrightarrow\langle\xi,Z\eta\rangle ,
$$
则
$$
                        \Phi_n(Z_n)\longrightarrow\Phi(Z).         \tag{1}
$$
$\Phi$ 在 $\mathcal M(U)\bar\otimes\mathcal M(V)$ 上是切线的物理联合态，$\mathcal M$ 是 t13v 的乘法和重采样网。特别 (1) 允许测量算子 $Z_n$ 在两边之间纠缠，且不要求它们自身强收敛。

## 密度和带辅助变量的向量

先省略格标。取两份有界缓冲 $e,f$ 环绕 $U,V$ 边界，并使它们相距严格正，$u,v$ 为两端自旋或面迹，$r$ 为余部。要求 $u$ 与 $(r,f,v)$ 保持正距，$v$ 与 $(r,e,u)$ 保持正距。缓冲可用坐标直角多边形并。令
$$
 \begin{gathered}
     m=(e,r,f),\qquad
     q(e,f)=\frac{d\pi_{e,f}}{d(\pi_e\pi_f)},\\
     p(u,v,m)=
          \frac{d\pi(du,dv\mid m)}
               {d(\pi(du\mid e)\pi(dv\mid f))},\\
     \nu=\pi_{u,e}\,\pi_{v,f}\,\pi(dr\mid e,f),\qquad
     D=\sqrt{d\pi/d\nu}=\sqrt{qp}.
 \end{gathered}                                                       \tag{2}
$$
在两份独立整面记录 $\alpha=(u,e,c_1),\ \zeta=(v,f,c_2)$ 上记
$$
        A(\alpha)=\sqrt{\frac{d\pi(du\mid e)}
                              {d\pi(du\mid e,c_1)}},\qquad
        B(\zeta)=\sqrt{\frac{d\pi(dv\mid f)}
                              {d\pi(dv\mid f,c_2)}} .
$$
由任意公共条件下的[分片密度比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)，上述各密度有一致的严格正双向界。$p$ 可依次给出 $u$ 和 $v$，$q$ 是分离组的核。若 $v$ 无界则其余三组 $u,e,r$ 均有界，比较 $v$ 的条件比时在另一侧分片。

在 $\pi(d\alpha)\pi(d\zeta)\pi(dr\mid e,f)$ 的空间中取向量
$$
                   A(\alpha) B(\zeta) D(u,v,m).
                                                                    \tag{3}
$$
其范数为一，因为先乘 $A^2B^2$ 后，给定各自面余部的 $u,v$ 律就变成只给 $e,f$ 的两个条件边际。取一份共用辅助空间，在每个 $(e,f)$ 处把 $L^2(\pi(dr\mid e,f))$ 可测地等距嵌入其中，具体选择见末节。这就使 (3) 真正在双面和辅助空间的张量积上实现。对辅助空间取偏迹，在格上、极限上分别给出 $\Phi_n,\Phi$。

在格上，第一份整面中的面站 $u$ 因子按 $\pi(du\mid e,c_1)$ 的平方根搬到计数测度，第二份整面中的 $v$ 同理。此时 (3) 在两端计数测度中的向量为 $\sqrt{q(e,f)}\sqrt{\pi(u,v\mid m)}$，辅助变量与 $c_1,c_2$ 的其余部分无关。故对两端任意联合矩阵，先在各 $m$ 下取这种平方根波的矩阵元，再按 $m$ 的真实边际积分，正是单面上的联合态。这里若 $v$ 无限，只对它的有限格站子集搬到计数测度，其余 $v$ 用条件测度作直积分。等式在全部有限子集成立即给正规延拓。

## 需要的强收敛

$A_n\to A,B_n\to B,q_n\to q,p_n\to p$ 均可在相应的原磁记录共同耦合下取每个有限 $L^s$ 强收敛。说明 t13s [投影稿](../../20261211-tangent-uniqueness/fk/projection.md#割去一圈薄带)在这里的使用范围。对有正距的两组 $a,b$ 和任意其余直角片记录 $c$，条件比
$$
           \frac{d\pi(da\mid b,c)}{d\pi(da\mid c)}
              =\frac{d\pi(db\mid a,c)}{d\pi(db\mid c)}
$$
允许交换目标侧，使它有界。切成有限小矩形，逐块用条件概率链式，其余已知记录可有缺口。对一小矩形选位于它和对侧之间的正方形截面，割去条件资料中沿该截面的薄带，所余对应投影稿的四核 (4)。薄带误差按该稿给出，故有强收敛。$p$ 的两个条件因子分别取目标 $u$ 对 $(r,f)$ 给定 $e$，及 $v$ 对 $(u,e,r)$ 给定 $f$。参考的 $\pi(du\mid e)$ 及 $\pi(dv\mid f)$ 与其余记录相接也不影响这一步。

因 $D_n$ 和其逆一致有界，对任意 $\epsilon>0$，可先在极限原态用有界连续磁柱函数的有限和
$$
                D^*=\sum_{j=1}^l L_j(u,e)\,R_j(v,f)\,H_j(r)
                                                                    \tag{4}
$$
在均方中逼近 $D$。同一公式在格上写作 $D_n^*$，则
$$
 \limsup_n\|D_n-D_n^*\|_{L^2(\nu_n)}
                 +\|D-D^*\|_{L^2(\nu)}\le\epsilon
$$
可以达到。此处用 (2) 的有界密度先在真实联合律下逼近，再换到参考律。把 (3) 中的 $D$ 换成 (4) 所致的向量误差恰是上式的单项范数，故相应的双面态在泛函范数中的误差至多 $\epsilon(2+\epsilon)$ 的上极限。

## 共用的辅助空间

取一列模至多一的有界连续磁柱函数 $H_j(r)$，线性张成在 $L^2(\pi_r)$ 中稠密，(4) 只用其中有限多项。可取由可数个紧含在 $r$ 的矩形迹所生成的有理频率指数。现在在每个 $(e,f)$ 上取正矩阵
$$
           G_{ij}(e,f)=2^{-i-j}
                       E_\pi[\overline{H_i(r)}H_j(r)\mid e,f],
                       \qquad i,j\ge1 .
$$
取 $L^2(\pi(dr\mid e,f))$ 到 $\ell^2\oplus\ell^2$ 的可测等距映射，使
$$
                   H_j\longmapsto
                           \big(2^j \sqrt{G(e,f)}\,e_j,0\big).
                                                                    \tag{5}
$$
$e_j$ 是标准基。该映射保持全部内积，包括退化情形。闭张成的正交补可用另一份可数柱函数稠密族逐纤维作可测 Gram–Schmidt，送入第二个 $\ell^2$。在每个格上也这样作，$H_{j,n}$ 为同一磁测试，取整时只用 $r$ 内的站，任意固定 $j$ 的测试在充分细时已紧含。正交补不要求随格距收敛。

由 t13s [格片条件均值 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)，各固定矩阵元在格上向其极限强收敛。此步先在 $(e,f)$ 的真实联合律下，用只读 $e,f$ 的有界连续磁柱函数逼近条件均值，再利用 $q_n$ 的双向界换到两边独立的真实边际。矩阵各元一致受 $2^{-i-j}$ 上盖，故 $G_n\to G$ 在两份独立整面耦合下依算子范数依概率收敛，$\sqrt{G_n}$ 同样成立，范数一致有界。于是 (4) 对应的辅助空间向量
$$
        A(\alpha)B(\zeta)
                \sum_{j=1}^l L_j(u,e)R_j(v,f)
                          \big(2^j\sqrt{G(e,f)}\,e_j,0\big)
$$
在格上向其极限强收敛，固定 $l$ 后每个 $2^j$ 只是常数。由 (4) 的一致误差，原来 (3) 在这一选择下也强收敛。对任意 (1) 中的 $Z_n$，先截取辅助空间固定有限多个方向，再由强收敛控制尾，即得 (1)。

最后核对极限态。任取 $U,V$ 内的固定乘法和重采样生成元词，格上按 t13s [投影传递 (2)](../../20261211-tangent-uniqueness/fk/projection.md) 强星收敛，张量积也如此。在单份整面上这些词的全部联合配对同样收敛。由 (1) 和格上的联合态恒等式，$\Phi$ 在两个生成代数上的限制正是物理联合态。按[分裂表示](../../20261211-ising-kac-fold/modular/split.md#扩大两个代数) 对该联合态取正规空间张量积版本，与 $\Phi$ 的限制一致。生成元只需内含矩形，见[平面可加性](slice.md#平面可加性)。

若只测试与 $e,f$ 乘法对易的算子，(5) 用有限多个 $H_j$ 各自的有限 Gram 矩阵也可。对于任意双面测试，不同 $(e,f)$ 间的辅助向量重叠会影响矩阵元，因而在 (1) 中固定了整个可数族的实现。
