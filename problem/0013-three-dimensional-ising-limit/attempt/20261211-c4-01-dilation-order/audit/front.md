# 无界有效源的径向截断与穿根尺度

本端 ising-01，Lacia。候选。采用[外探针 (5)–(7)](probe.md)、[多盒第二根 (2)][patch]、[局部块留数 (1)][filter]、[两窗矩阵 (5)][block]、05 端[清环 (1)][barrier]及[无源小盒 (3)][reflux]。本页单独给出一条硬截断准则。即使[法向的平方根积分][weight]发散，也可使用此准则。格上与切线上游按原来的核验状态使用。

## 结论

用[总质量稿 (1)、(3)–(5)][mass]的场对 $(Z,W)$，同取 $g_Z(1)=1$，记 $g=g_Z$。第一根截顶时只需该稿沿一列 $\epsilon_j\downarrow0$ 成立的条件。对非负局部有限测度 $\sigma$ 取
$$
   F_U(\sigma)=\sup_{r>0}F_U(\sigma|_{Q_r}),\qquad
        Q_r=Q_r(0),\qquad U=Z,W ,
$$
紧支测度按[固定测度 (1)][charge]。则
$$
 \boxed{\begin{gathered}
     F_W(\sigma)\le1,\qquad
     \lim_{r\to\infty} F_W(\sigma|_{Q_r^c})<1,\qquad
     \lim_{r\to\infty}g(r)\sigma(Q_r)=0,\\
     \sup_x F_W(\sigma|_{Q_d(x)})\le1-\rho
                          \quad\text{某个 }d,\rho>0\\
            \Longrightarrow\quad F_Z(\sigma)<1 .
 \end{gathered}}                                                    \tag{1}
$$
允许 $\sigma$ 总质量无穷、近对角二点能量无穷。固定半径上的余量只需在每个紧集上分别存在，因为远尾假设已经覆盖充分远的球。若远尾首根倒数趋零，则质量条件由[球质量界][energy]自动满足，先分去固定内盒再用其外的首根上盖即可。

特别在[外探针稿 (7)](probe.md#斜率给固定盒内的早根)中，若法向不消失，则有效源 $\sigma=\sigma_Z$ 满足 $F_Z(\sigma)=F_W(\sigma)=1$。因此它至少有一项失控。或有任意远的外尾首根倒数为一，或有一列 $r$ 趋无穷时 $g(r)\sigma(Q_r)$ 有正下界，或有一枚有限位置周围的 $W$ 局部首根倒数在所有小球上都为一。若外尾有余量，最后的有限位置由小球中心的紧性得到。

## 实移时加上一份外窗

先在单场上写 $m_C(B)=-D_C\log M(B)$。对有界紧支非负体窗 $B,C$，
$$
     F(B)<1,\qquad F(B+C)\ge1
          \quad\Longrightarrow\quad
                    1\le F(C)+m_C(B).                              \tag{2}
$$
确实令 $\Lambda(t)$ 为 $z\mapsto M(t B+z C)$ 的首枚正根倒数。先取有限正键连通图。若 $C\ne0$，该根存在且单纯，用[实移根 (1)–(4)][sector]及所引原格有限图结论。由隐微分，$\Lambda'(t)$ 恰是 Pick 函数 $z\mapsto m_B(tB+z C)$ 在这枚根处的 $1/(1/\Lambda(t)-z)$ 留数乘 $\Lambda(t)^2$。按[实移法向 (3)][attenuation]，它至多为该函数在零处的一阶导数 $D_B m_C(t B)$。在 $0\le t\le1$ 积分，$\Lambda(0)=F(C)$ 且 $m_C(0)=0$，得 $\Lambda(1)\le F(C)+m_C(B)$。若 $F(B+C)\ge1$，沿 $z\in[0,1]$ 达到首根，故 $\Lambda(1)\ge1$。固定体窗先将两窗同乘 $1+\delta$，使前提都有余量，传格极限后送 $\delta\downarrow0$。

下面常将 $B$ 取为紧支测度，$C$ 取为可无界支撑的正测度。此时应用 (2) 的约定是先把 $B,C$ 同乘一枚固定的 $1+\delta$，取 $F((1+\delta)B)<1$，再把 $C$ 用大盒限制，随后用同一正核对两窗磨光。只要 $F(B+C)\ge1$，有余量的两条件在充分大盒、充分细磨光上均成立。以下只对右端取上盖，最后让 $\delta\downarrow0$。这里不要求 $\sigma$ 本身可用作磁场随机变量。

在 $Z$ 上，若 $\operatorname{supp}B\subset Q_r$、$\operatorname{supp}C\subset Q_R^c$、$R\ge 8r$ 且
$$
               F_Z(B)<1,\qquad g(R)J_Z(B)\le c_* ,
$$
有
$$
               m_C(B)\le C_* g(R) J_Z(B)\,
                          \sup_{s\ge R}g(s) C(Q_{2s}) .                  \tag{3}
$$
常数 $c_*>0$ 充分小，上式对测度按前述上极限理解。确实把外窗按 $|x|_\infty\asymp s$ 分层。以每层固定枚无源小盒覆盖，每盒放在一段半径为 $s$ 的固定小倍数的无源清环中，取平移后的环心，使该盒落在清环的中段。用[清环 (1)][barrier]控制全正相位，再在盒的中心小区用[无源小盒 (2)–(3)][reflux]得该处单位质量探针的磁化上盖 $C g(s)^2 J_Z(B)$。只用 $g(s)\lesssim g(R)$，可预先取 $c_*$ 足够小。对固定光滑窗可按原格逐站式求和，或用有限个光滑非负分片。因此每层代价至多常数乘 $g(s)^2 J_Z(B) C(Q_{2s})$。按 $g(s)$ 几何求和即得 (3)。磨光时把 $8$ 留出的一圈余量略缩，先对固定盒和固定 $\delta$ 传递，$J_Z$ 由[固定测度稿][charge]的单腿紧盘收敛及首根余量传递。缩小 $c_*$ 可为各处留严格余量。

## 第一根与其它根分离

反设 $F_Z(\sigma)=1$。写
$$
        B_r=\sigma|_{Q_r},\quad C_r=\sigma|_{Q_r^c},\quad
        M_r=|B_r|,\quad \delta_r=1-F_Z(B_r).
$$
两场 $F_U(B_r)\uparrow1$。给半径充分大的 $r$，对 $B_r$ 用同一枚固定形状的核作趋零磨光。两场所有这些实现的第二根倒数均有统一上盖 $1-\gamma$，其中 $\gamma>0$。确实取固定 $r_0$ 及 $0<\eta<1/4$ 使 $F_W(C_{r_0})<1-2\eta$。在磨光后全窗 $f$ 中，$h$ 为 $B_{r_0}$ 的磨光。因磨光是对平移平均，充分细时每个半宽 $d/2$ 的球仍有 (1) 的余量，$h$ 有共同紧支，$F_U(f-h)\le1-2\eta$。

若 $\lambda_{2,U}(f)\to1$，取 $s\downarrow0$ 足够慢，使 $1-\lambda_2=o(s)$。在 $h,f-h$ 的[两窗矩阵 (1)](block.md)中，记全矩阵为 $T$，第一块投影为 $P$。任一前两名的张成空间中的单位向量 $x$ 满足
$$
         1-o(s)\le\langle x,Tx\rangle
                   \le (1-2\eta)+2\|P x\|+\|Px\|^2 ,
$$
因为 $\|T\|\le1$ 且第二块上界为 $1-2\eta$。故 $\|Px\|\ge\eta/3$。于是 $\langle x,(I+sP)^{-1}x\rangle\le1-c_\eta s$。按惯性，$\lambda_2(f+s h)\ge1+c'_\eta s$，与[多盒稿 (2)][patch]矛盾。

当 $F_U(f)$ 充分近一时，按凸性和齐次性，
$$
                       D_h F_U(f)\ge F_U(f)-F_U(f-h)>\eta .
$$
把 $f,h$ 同除以 $F_U(f)$，每个半宽 $d/2$ 的球仍有至少 $\rho/2$ 的首根余量。用固定有限个半宽 $d/4$ 的球覆盖 $h$ 的共同支撑，其中一球必有固定正法向。由[局部块留数 (1)][filter]，在首枚倒根上的磁谱质量有共同正下界。故以[单腿正分式][odd]和[固定测度 (1)][charge]传磨光极限可写
$$
   J_U\left(\frac{B_r}{1+s}\right)
           =\frac{p_{U,r}}{1+s-F_U(B_r)}+O_\gamma(M_r),
               \qquad |s|<\gamma/4,\quad p_{U,r}\ge c>0.           \tag{4}
$$
这里 $p_{U,r}$ 为首枚倒根处的谱质量之半，另一个分母 $1+s+F_U(B_r)$ 已并入误差。确切地，所有正谱都支在 $[0,1-\gamma]$ 和孤立的首枚倒根上，各固定阶矩的传递唯一决定极限测度。只在真正体窗上计根，(4) 的负 $s$ 读数意指这些体窗在避开首极点时的极限。

若某个充分大的有限 $r$ 有 $F_Z(B_r)=1$，(4) 的正质量直接违反[总质量稿 (2)][mass]，因为此时 $M_r$ 有限。因此 $\delta_r>0$。下文省略 $Z$ 的场标，写 $p_r=p_{Z,r}$、$J_r=J_Z(B_r)$。由 (4) 特别有 $J_r\ge p_r/\delta_r$，因为余下各项在 $s=0$ 非负。

## 选切面及第一次大磁荷

现使用 (1) 的质量假设
$$
                  g(r)M_r\longrightarrow0 .                      \tag{5}
$$
在每个 $[l,2l]$ 上可选择不带质量的一张壁，使
$$
                  G_Z(B_r,C_r)\le e(l),\qquad e(l)\to0 .          \tag{6}
$$
$G_Z$ 表零场二点配对。按[分区稿 (4)–(5)][local]平均半径，两端都在 $Q_{4l}$ 内时，固定一点后按距离层相加至多付 $C g(l)$，再乘 $M_{4l}$。更远的点与 $Q_{2l}$ 的配对按外层相加至多 $C g(l)M_{2l}$。用 (5) 得 (6)。以下选取的半径均保留这个上盖。对固定有限两片，磨光后的二点配对趋向原值，因为磨光后的核受原核固定倍数上盖，离对角连续，(6) 保证可积。

设 $r,R$ 均按 (6) 选择，$R\ge8r$，$g(R)J_r\le c_*$。下节先证明
$$
                  \delta_R=o(\delta_r) \qquad(r\to\infty).         \tag{7}
$$
由此得到 $\limsup_{r\to\infty}g(r)J_r=\infty$。否则取固定大 $K$，任一 $R\in[Kr,2Kr]$ 均满足磁荷上盖，故能按 (6) 一直迭代 (7)。由滑动幂，$g(R)/g(r)$ 在该区间有正下界，因而 $g(R)/\delta_R$ 沿迭代趋无穷，与 $J_R\ge c/\delta_R$ 和假定上盖矛盾。可在使 $g(r)J_r$ 发散的半径上同时要求 (6)，把半径向外移到其两倍以内即可，由 $J_r$ 非减及滑动幂只损失固定因子。

## 在固定内窗上比较两段外窗

证明 (7)。记 $D=B_R-B_r$。先取 $L>R$ 并将 $B_r,D,B_L-B_R$ 同时磨光，随后同除以 $B_L$ 的磨光窗在 $Z$ 的首根倒数。所得三窗分别记为 $f,w,v$，满足
$$
     F_Z(f+w+v)=1,\quad F_Z(w+v)\le1-\eta,\quad
     G_Z(f,w)+G_Z(w,v)=o(1).
$$
在每次给定 $r,R$ 后先取充分大的 $L$ 再取充分细的磨光，使共同乘数任意接近一。下文所有小量均按此顺序传递。特别 $F_Z(f)<1$，$\lambda_{2,Z}(f)\le1-\gamma/2$。由 (3) 及 (5)，$m_v(f)=o(1)$。确实 (3) 末项上确界由常数乘 $\sup_{s\ge R}g(s) M_{4s}$ 上盖，磨光及共同乘数用严格余量。

再用 $m_w(t f)$ 的正分式。首枚根的 $1/(1/F(f)-t)$ 留数为 $D_wF(f)/F(f)$，由隐微分得到。其余正根倒数均至多 $1-\gamma/2$，总谱质量为 $G_Z(f,w)$。故
$$
         m_w(f)=\frac{2 F(f)}{1+F(f)}
                        \frac{D_w F(f)}{1-F(f)}
                             +O_\gamma(G_Z(f,w))\le 1+o(1).
$$
最后一步用 $D_w F(f)\le F(f+w)-F(f)\le1-F(f)$。取 $K_f(w,v)=-D_w D_v\log M(f)$，由[未截断二点的损失非负][delete]，
$$
           0\le K_f(w,v)\le G_Z(w,v)+m_w(f)m_v(f)=o(1).
$$

记 $\Lambda_f(w)$ 为 $z\mapsto M(f+z w)$ 的首枚正根倒数，无正根时作零。在[两窗矩阵 (5)][block]的近似中，另加一份固定实背景 $f$。实际用多项式
$$
 E\prod_j (1+i f_j \sigma_j/N)^N
          (1+i z w_j\sigma_j/N)^N
          (1+i y v_j\sigma_j/N)^N
$$
再除以在 $z=y=0$ 的值。它仍为二元实稳定多项式，固定实背景有单位模活动量，稳定性可从严格上半平面传到这个实边值。归一后常数为一，故不恒零。混合负对数导数过极限为 $K_f(w,v)$，不再假设正负谱成对。按[两窗上界 (3)][block]的二次型论证，只用矩阵的上端，得到
$$
  \big(1-\Lambda_f(w)\big)\big(1-\Lambda_f(v)\big)
                    \le K_f(w,v),
                    \qquad \Lambda_f(w+v)=1 .
$$
这里 $F_Z(f+w+v)=1$，所有前段由首根前域的单调性和简单根的正法向确定。由 (2) 的证明有 $\Lambda_f(v)\le F(v)+m_v(f)\le1-\eta/2$，因而 $\Lambda_f(w)=1-o(1)$。正根倒数上界及乘积不等式都只读有限表的首根，再取格极限。令 $z_*=1/\Lambda_f(w)=1+o(1)$。

最后回到无背景的 $f,w$ 两窗矩阵，写
$$
       T=\begin{pmatrix}A&Q\\Q^*&E\end{pmatrix},\qquad
          \|Q\|^2\le G_Z(f,w)=o(1).
$$
有 $\|E\|\le1-\eta$。取 $W_*=\operatorname{diag}(I,z_*I)$，$W_*^{1/2}T W_*^{1/2}$ 的一枚特征值为一，单位特征向量为 $(x,y)$。以 $P$ 投影到 $A$ 的第一枚正特征向量，则
$$
   (I-A)x=\sqrt{z_*}Qy,\qquad
   (I-z_*E)y=\sqrt{z_*}Q^*x,\qquad
   \|(I-P)x\|\le(2/\gamma)\sqrt{z_*}\|Q\|\|y\| .
$$
故
$$
    (\eta/2)\|y\|^2\le\langle y,(I-z_*E)y\rangle
      =\langle x,(I-A)x\rangle
       \le 1-F(f)+O_\gamma(\|Q\|^2)\|y\|^2 .
$$
从而 $\|y\|^2\le(4/\eta)(1-F(f))$。在 $W_*^{1/2}(x,y)$ 上读 $T$ 的 Rayleigh 商，
$$
       F(f+w)\ge (1+(z_*-1)\|y\|^2)^{-1}.
$$
所以 $1-F(f+w)=o(1)(1-F(f))$。先传磨光，再令 $L\to\infty$，得到 (7)。只用两张不同的二元矩阵，没有为三个窗选共同表示。

## 从一张壁走到下一张壁

在满足 (6) 的大半径 $r$ 处，若 $g(r)J_r$ 大于一枚充分大的固定常数，选 $R\ge 8r$，仍满足 (6)，且
$$
                  c_1\le g(R)J_r\le c_* .                          \tag{8}
$$
确实先在二幂上取首次小于 $c_*$ 的充分小固定倍数，再在下一倍区间选壁，相邻尺度的比较常数固定。由 (5)，
$$
              M_R=o(J_r),\qquad J_r=(1+o(1))p_r/\delta_r .          \tag{9}
$$
所有小量在这样的步骤上随 $r\to\infty$ 一致。由 (7) 已有 $\delta_R=o(\delta_r)$。在 $s=\delta_r$ 处用 (4)，因正系数有
$$
           \frac{p_R}{\delta_r}+C_\gamma M_R
               \ge J_Z(B_R/(1+\delta_r))
               \ge J_Z(B_r/(1+\delta_r))\ge\frac{p_r}{2\delta_r}.   \tag{10}
$$
由 (9) 得 $p_R\ge p_r/3$。于是
$$
 \boxed{\quad
       \frac{\delta_R}{\delta_r}=o(1),\qquad
       \frac{M_R\delta_r}{p_R}=o(1),\qquad
       g(R)J_R\longrightarrow\infty .
 \quad}                                                            \tag{11}
$$
末项由 $J_R\ge p_R/\delta_R$、(8)–(9) 得到。因此从 (7) 给的一枚充分晚的壁开始，(8) 可以一直迭代。这里只在 (7) 的证明中使用相隔八倍半径的清环，贴壁部分用 (6) 支付。

## 任意趋零步长都能穿根

记迭代得到的半径为 $r_n$，下标 $n$ 表所取的半径。对任一指定的 $s_j\downarrow0$，沿子列总能取 $n=n(j)\to\infty$ 使
$$
                    \delta_n=o(s_j),\qquad s_j M_n=o(p_n).        \tag{12}
$$
先取 $\delta_n\le s_j<\delta_{n-1}$。若沿子列 $\delta_n/s_j\to0$，由 (11) 的第二项即可。否则沿子列 $s_j=O(\delta_n)$，改用下一张壁即得。此处允许给定的步长任意稀疏。

取 $s=s_j=\epsilon_j$，其中 $m_j=1+o(\epsilon_j)$、$b>1$ 为[总质量稿 (3)–(5)][mass]的常数。对 $v=B_{r_n}$ 写 $p_Z=p_n,\ p_W=p_{W,r_n}$。因 $1\ge F_W(v)\ge F_Z(v)=1-o(s)$，在 $v/(1+s)$ 上用首根前序和 (4)、(12) 得
$$
                           p_W\ge(1-o(1))p_Z .
$$
固定 $0<k<1/2$，取 $u=v/(1-ks)$。两侧 $u/m_j$ 在 $Z$ 和 $u$ 在 $W$ 均恰过一根，$F_W(u)<1+s$。且
$$
 \begin{aligned}
         J_Z(u/m_j)&=-(1+o(1))p_Z/(ks),\\
             J_W(u)&=-(1+o(1))p_W/(ks),\\
        J_W(u/(1+s))&=(1+o(1))p_W/((1-k)s).
 \end{aligned}
$$
计数和严格余量均在每步充分细的共同磨光窗上成立，磁荷读数再取磨光极限。因 $k<1/2$，有 $-J_W(u)>J_W(u/(1+s))$，故[穿根反向序 (5)][mass]给 $J_Z(u/m_j)\le bJ_W(u)$，与 $b>1$ 矛盾。至此得到 (1)。

本页不排除局部或远尾的首根倒数趋于一。也没有去掉 (5)，因为 (9) 需要新取一盒的总质量能由上一盒的磁荷以任意小比例支付。

[patch]: ../terminal/patch.md
[filter]: ../walk/patch.md
[block]: ../rank/block.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[reflux]: ../walk/reflux.md
[weight]: ../check/weight.md
[mass]: ../rank/mass.md
[charge]: ../walk/charge.md
[sector]: ../rank/sector.md
[attenuation]: ../walk/attenuation.md
[energy]: ../../20261211-ising-c4-09/limit.md
[local]: ../rank/local.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
