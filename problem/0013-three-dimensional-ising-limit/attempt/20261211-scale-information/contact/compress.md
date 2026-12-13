# 小损失时把两场的算子压到相同的原格概率空间

Lacia，ising-max-04（t180）。候选。接[整分布小损失 (1)–(6)](scatter.md)、[同一算子 (1)–(4)](resolvent.md)（303270a3），09 [同内表 (1)](../../20261211-ising-c4-09/projection/interior.md)（7aa77c7b）、[方向 (1)–(4)](../../20261211-ising-c4-09/projection/active.md)与[有序分式 (1)–(2)](../../20261211-ising-c4-09/projection/ordered.md)（33b250bf）、[穿根系数 (1)–(2)](../../20261211-ising-c4-09/projection/continuity.md)与[补偿 (2)–(5)](../../20261211-ising-c4-09/projection/recharge.md)（688a480d）。把正方向换为每行任意的有号格常值权。以下表在各自恰根剂量对齐，未改成按 $M(c)$ 调整的场。

## 共同空间

取小损失稿保留盒列、同一中央格族和有源方向。按该稿的一张放大盒作单位，使 09 的中央标均在 $Q_{1/8}$ 内。记 $e=e_D\to0$，$P$ 为好切面内区。$U=Z,W$，各自
$$
    f_U=v_U+k_U,\qquad v_U=f_U|_P,\qquad
    a_U=t f_U|_{B_D},\qquad
    h_i=D_iJ_U(v_U),\qquad \alpha_i=D_iF_U(f_U).
$$
$v_U$ 为内表。另有 09 补偿 $b_U\le v_U$。两方向按大侧和小侧分别是相同原格表和它除以 $\rho$。写
$$
   d_a=\int\alpha_i\,da_U(i),\qquad d_b=\int\alpha_i\,db_U(i),
       \qquad d\nu_U(i)=\frac{\alpha_i}{d_a}da_U(i),\qquad
         c_U(i)=\frac{e\,\alpha_i}{d_a h_i}.
$$
$d_a,d_b$ 在两场相同，$d_a/d_b\asymp e$。$\nu_U$ 是位置概率，两者推到有源格上的概率 $\nu$ 完全相同。确实每个有源格的首根方向导数相同。$d\mu_U=h_i\,da_U(i)=e\,d\nu_U/c_U$，$c_U$ 一致有正上下界且沿列渐近一致连续，按穿根系数 (1) 及 $A_U d_a\asymp e$。

在 $L^2(d\nu_U)$ 上以核
$$
                  \widetilde K_U(i,j)=
                   \frac{e\,k_{ij}^U(v_U)}{\sqrt{c_U(i)c_U(j)}}
$$
定义算子。$\iota_U$ 将格函数提升为格常值，$\iota_U^*$ 是按 $\nu_U$ 的格内平均。置
$$
                         T_U=\iota_U^*\widetilde K_U\iota_U .
$$
两侧 $T_U$ 为 $L^2(\nu)$ 上的自伴半正定矩阵，逐项非负，行和一致有界。对原格任意有号实权 $|\varphi|\le1$，
$$
 \boxed{\begin{aligned}
       \sup_{|\varphi|\le1}
       \left(\langle\varphi,T_Z\varphi\rangle_\nu-
                         \langle\varphi,T_W\varphi\rangle_\nu\right)
                                           &=o(1),\\
                 \langle1,T_U1\rangle_\nu&\asymp1 .
 \end{aligned}}                                                     \tag{1}
$$
对 $|\varphi|\le c$，$c>0$ 充分小固定，记
$$
             Q_U(\varphi)=\langle1,\varphi(I-T_U\varphi)^{-1}1
                                                        \rangle_\nu .
$$
在给定权上定义补偿 $\lambda_U$ 为
$$
                    F_U(f_U+\varphi a_U-\lambda_U b_U)=1 .
$$
则
$$
     \boxed{\qquad
          \frac{d_b}{d_a}\lambda_U=Q_U(\varphi)+o(1),\qquad
                 Q_Z(\varphi)\le Q_W(\varphi)+o(1).
           \qquad}                                                  \tag{2}
$$
误差一致于所列权，包括原格数趋于无穷。第一行 (1) 对绝对值至多一的权成立，未要求对 $L^2$ 单位球一致。

## 格平均保留整个微观输入

$\widetilde K_U$ 与[同一算子](resolvent.md)的 $K_U$ 由乘以 $\sqrt{e/c_U}$ 的等距映射共轭。若两者直接对相同位置函数作用，还有
$$
        \|\widetilde K_U-K_U\|_{\infty\to\infty}=o(1).
$$
因积分时只相差比值 $\sqrt{c_U(j)/c_U(i)}$，近对角用 $c_U$ 的连续模及算子行和；距离至少 $\delta$ 时用 $k_{ij}\lesssim g_\delta$ 及 $|\mu_U|=O(e)$。先固定 $\delta$ 再送零。又
$$
 \boxed{\qquad
          \|(I-\iota_U\iota_U^*)\widetilde K_U\|_{\infty\to\infty}
                =o(1),\qquad
          \|\widetilde K_U-\iota_U T_U\iota_U^*\|_{2\to2}=o(1).
          \qquad}                                                   \tag{3}
$$
只须证明 $K_U$ 对任意 $|\psi|\le1$ 的输出在格内振幅趋零。对实 $|s|\le c$ 和 $i,i'$ 同格，考察
$$
         L(s)=\log\frac{h_i(v_U+s\psi a_U)}{h_{i'}(v_U+s\psi a_U)}
                                  -\log\frac{h_i(v_U)}{h_{i'}(v_U)} .
$$
按同内表 (1)，把两张输入各自截到该格中心为心、半宽为 $N$ 倍格宽的立方，产生一致 $o_{N\to\infty}(1)$ 的误差。固定 $N$ 后以格宽换单位，两表在这个固定紧集的密度有共同上盖，差的上确界为 $O(t)$，因为 $a_U\le t f_U$，用原格密度界。截断后一阶响应比相差 $o(1)$ 即使两表趋近首根。具体取反例，抽切线、标点位置和有界密度的弱星极限，$M^2h_i=M D_i H-H D_i M$、$H=M J$ 都有同一极限。按 05 [点标 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）在固定阶去碰撞管，余处用分离核和公共密度的乘积弱收敛，级数尾由 Wick 及远标界。极限在根前有 $h_i\ge1$，在根上由单根可见和法向正性得 $-H D_iM>0$。故比例连续，与所取反例矛盾。先送行再送 $N$，即 $L(s)=o(1)$。

在稍小实段上 $L''$ 一致有界，由[三阶余项 (4)](defect.md)的正向比值上盖和 $h_i$ 非负 Taylor 系数支配绝对方向导数。因而 $L'(0)=o(1)$，即 $2[(K_U\psi)(i)-(K_U\psi)(i')]=o(1)$。这给 (3) 首项。用行和及对称性，首项中的算子有共同 $1\to1$ 上盖，由 Schur 得 $2\to2$ 小量，再取伴随得末项。特别由预解式 (1)，对每个格常值 $|\varphi|\le c$ 有
$$
 \int\left|\sqrt{\frac{h_i(v_U+\varphi a_U)}{h_i(v_U)}}-
            \iota_U[(I-T_U\varphi)^{-1}1](i)\right|^2d\nu_U(i)=o(1).
                                                                    \tag{4}
$$
为将 $K_U$ 换成 $\widetilde K_U$，先在无穷范数用两者的小差，再用 (3) 的平方范数估计，所有 Neumann 级数都在统一的较小半径内。

## 根上补偿可以同时增减

以下省场标。$S=M(v+k)/(M(v)M(k))$，$A=-D_f M(f)/(M(v)M(k))$。比较 $v$ 与 $v+\varphi a-\lambda b$。先限制 $|\lambda|\le C_* e$，$C_*$ 大固定。走一条先作负改动再作正改动的折线，保留 $a,b$ 两类坐标，分别处理 $\varphi$ 的正负部。全程内表非负且在首根前，$J$ 的变差至多 $C_{C_*}e$，每个 $h_i$ 与旧值可比，沿 $b$ 变动时的相对变化为 $O_{C_*}(e)$。这些结论按有序分式 (2) 的证明，使用 $a+b$ 共同的逐点势上盖，按较小的统一可加段控制正改动，负改动用下表及反向积分。具体对中间表 $v'\le v+c(a+b)$，由[局部增量 (1)](load.md)在上表读两种非负方向，$D_b\log h_i(v')$、$D_a\log h_i(v')$ 皆有界，再由 $D_b J(v)\asymp1,\ D_a J(v)\asymp e$ 得总变差。这里的折线不需要 $\varphi$ 同号。

在合表未越首根的段上，穿根系数 (2) 给
$$
      -D_i^v S=(1+o(1))A\alpha_i\,h_i(v')/h_i(v)
              \quad(i\in Q_{1/8}).
$$
故取 $\lambda=C_*e$ 不可能在终点以前到根，因第一步删除的补偿贡献下盖 $c' C_*e A d_b$，正方向 $a$ 的绝对贡献至多 $C A d_a$。取 $-C_*e$ 时则必已在终点前到根，同理只考察未越根的段。所有此处的比值常数可先选在共同小段内，取定 $C_*$ 后再令行充分晚。端点随 $\lambda$ 连续严格，故唯一根在两者间。取解时整条折线均未越根，由先删后加和两个端点在根上。

写折线上 $a$ 的当前格权为 $\psi$，变化为 $d\psi$。除去补偿方向的位移时，$h_i(v')/h_i(v)$ 只改 $O(e)$。故由 (4)，沿 $a$ 的各段对 $-dS/(A d_a)$ 积分，等于在同段积分
$$
          \left\langle (I-T_U\psi)^{-1}1,
                        (d\psi)(I-T_U\psi)^{-1}1\right\rangle_\nu
                       =d Q_U(\psi)
$$
加 $o(1)$。此处只用固定段数，格权在无穷范数下的路长有界。补偿段若在 $a$ 方向后发生，需比较 $D_bJ(v+\psi a)$ 与初值。由 $D_b\log h_i\lesssim1$，沿 $a$ 对 $D_bJ$ 微分的绝对值至多 $C D_aJ\lesssim e$，且用正方向上盖可在积分内先取绝对值。再用 $\alpha_i/h_i\asymp 1/A$、$A d_b\asymp1$，故补偿段费用为 $-\lambda_U d_b/d_a+o(1)$。总积分为零，得 (2) 首项。

真极值格上两侧都用可行的同一未归一表，故在大侧的根处小侧至多为一，$\lambda_Z\le\lambda_W$。这给 (2) 次项。再将 $\varphi$ 换为 $s\varphi$，$|\varphi|\le1$，线性项相同，高于二次部分由 $C |s|^3$ 一致上盖，先送行再令 $s\to0$ 得 (1)。第二项由有源方向的 $D_a^2 J(v)\asymp e$ 和 $c_U$ 的正上下盖。

## 所得的全部小变分序等价于二次型序

反过来只要 (1) 首项，对每个 $|\varphi|\le c$ 沿 $T_r=(1-r)T_Z+rT_W$ 求导，$Q_r$ 的导数为
$$
        \langle u_r,(T_W-T_Z)u_r\rangle_\nu,\qquad
                   u_r=\varphi(I-T_r\varphi)^{-1}1 .
$$
$u_r$ 有共同无穷范数上盖，故积分给 (2) 次项。特别同一个小变分序不因多读任意高固定阶就自动给出两场相等。例如同一概率空间上的常数核 $0<A_Z<A_W$ 满足序且处处可比。实际核另受各倍率的场论限制，还须从这些限制取得反向信息。
