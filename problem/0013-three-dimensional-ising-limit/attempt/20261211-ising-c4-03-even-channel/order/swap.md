# 两个反对称换元消去单面核上的标量

ising-c4-03，Lacia。版本 1，2026-12-11。固定题定模型的一条实际磁切线，采用[局部重采样](resampling.md)的全部上游，另用 t13s [镜奇秩一 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)的磁行、[片迹条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)、本端[交线补洞 (4)–(6)](../trace/line.md)、[点标记 (5)、(9)](../mark.md)及[分离磁点解析性](../../20261211-scale-rigidity/mirror/infinity.md)。以下为条件证明。

## 结论

设 $H$ 属于[周期逼近稿](../../20261211-scale-rigidity/mirror/cycle.md)的 $\mathcal N_X$，且它在单张真面 $P=\{x_3=0\}$ 上的全部局部读数为零。则

$$
       \boxed{\qquad \lambda_H=0,\qquad H(JY)=0 .\qquad}            \tag{1}
$$

$\lambda_H$ 是[重采样稿 (2)](resampling.md)的共同极限，$J,Y$ 为该稿中的任一局部面权与单侧换元。只用 $H$ 在大半径上的三次界。证明将一个双孔换元的首项作两种估计。原格顺序比较给下盖，镜奇磁秩一和 $H$ 的二点消失给严格更小的上盖。下一步见[单面检出](single.md)。

## 局部镜奇读数

取两个孔心 $x_i=\pm e_1/2$，$i=1,2$，相距一。取 $K\ge 16$ 为待选大常数，$h>0$ 充分小使 $Kh<1/100$。各自在 $P$ 内取同心方片 $U_i\Subset V_i$，半宽 $h,Kh$。对应的开壳为 $2h<|x-x_i|_\infty<4h$。记孔内记录 $a_i$，环带记录 $e_i$，两孔外的全部面记录 $c$，故 $e_i$ 由 $c$ 读出。记

$$
   \nu_i=\mathcal L(a_i\mid e_i),\qquad
   p_i=\mathcal L(a_i\mid c),\qquad
   \nu=\nu_1\otimes\nu_2,\quad p=p_1\otimes p_2,\quad
   q=\frac{d\mathcal L(a_1,a_2\mid c)}{d\nu},\quad q_i=\frac{dp_i}{d\nu_i}.
$$

所有这些核均随给定的底面记录变化。由片迹条件比较，用磁滑动幂 $1/2<\alpha\le\beta<3/4$，

$$
      q_i=1+O(K^{-\alpha}),\qquad
      q=q_1q_2[1+O(h^\alpha)] .                                    \tag{2}
$$

第一式给定 $e_i$ 后比较 $a_i$ 与 $c$ 中其余记录，第二式给定 $c$ 后比较两孔。特别地，$p_{i\mid j}=\mathcal L(a_i\mid c,a_j)$ 与 $p_i$ 的密度比为 $1+O(h^\alpha)$。

取独立私有数使 $b=(b_1,b_2)$ 给定底面后服从 $\nu$。这里的 $b_i$ 仅指补表。令 $m_i$ 为孔心附近半宽 $h/8$ 的平面磁平均除以 $g(h)$ 后作奇截断，阈值 $M$ 稍后固定。写

$$
 J_i=m_i(b_i)-m_i(a_i),\qquad
 W_i^+=\int J_iY_i\,d\omega_i,\quad W_i^-=\theta W_i^+,\quad
 F_i=(W_i^+-W_i^-)/2 .
$$

$Y_i$ 用[重采样稿 (3)](resampling.md)，$V_i$ 取上述较宽的环带。该稿的证明只需开壳与 $P\setminus V_i$ 分离。$W_i^\pm$ 一致有界，只读距 $x_i$ 为 $O(Kh)$ 的记录。$F_i$ 对 $\theta$ 奇且对全场翻号奇。后者由全部条件律在同时翻号下的协变和 $m_i$ 的奇性得到，先积私有数故不需逐个抽样函数翻号协变。

$Y_i\theta Y_i$ 实行给定环带、两侧开壳和外部后 $a_i,b_i$ 的互换。互换将 $Y_i$ 换成 $1/Y_i$，将 $J_i$ 换成 $-J_i$，且不碰另一处权。用共同大球外的密度代表 $H$，故

$$
    H(W_1^-W_2^+)=-H(W_1^+W_2^+),\qquad
    H(F_1 F_2)=H(W_1^+W_2^+).                                     \tag{3}
$$

其余两种组合由镜像得到。

## 同时改动两孔

令 $Y=Y_1Y_2$，$J=J_1J_2$。两处交换逐次应用，给出 $Y\theta Y$ 所对应的联合互换。给定整面和私有数后两侧独立同律，故对正高度远窗 $A_t$、$t$ 充分大，有

$$
 u_Y^2=\frac{q(b)}{q(a)},\qquad
 \Gamma_P(Y,A_t)=u_Y[U(b)-U(a)],\qquad
 U(a)=E[A_t\mid c,a].
$$

这里 $A_t$ 是[有限面片稿](../plane/slit.md)的归一正磁窗。第一式把交换恒等式与任意面测试及补表测试配对。第二式再乘远读数 $A_t$，左侧为 $u_Y E[Y A_t\mid c,a,b]$，右侧为 $q(b)U(b)/q(a)$。不要求两个正侧权给定面后独立。

[重采样稿 (5)–(9)](resampling.md)适用于这个联合权。确实 $Y\theta Y$ 的联合互换在只读两孔及任意额外局部面权时仍给局部面权，$Y$ 正上下有界且支撑在一个固定上半盒，(6) 的近远预测和 (8) 的中心化估计仍适用。代入 (3) 得

$$
 \begin{aligned}
     -2H(F_1F_2)&=\lambda_H \lim_{t\to\infty} I_t/N_t,\qquad
             N_t=E\Gamma_P(A_1,A_t)^2\asymp t^{-3},\\
     I_t&=E_c\iint \sqrt{q(a)q(b)}J_1J_2
                       [U(b)-U(a)]^2\,\nu(da)\nu(db).
 \end{aligned}                                                     \tag{4}
$$

$E_c$ 按真实的孔外边际求平均。下文证明固定 $M,K$ 后，对全部充分小的 $h$ 及充分大的 $t$，

$$
                   I_t\ \ge\ c_0\, t^{-3} h^2/g(h)^2 .             \tag{5}
$$

## 两个补表间的混合差

在给定 $c$ 后按乘积律 $p$ 写正交分解

$$
   U=\bar U+d_1(a_1)+d_2(a_2)+d_{12}(a_1,a_2),
   \quad \bar U=E_pU,\quad d_i=E_p[U\mid a_i]-\bar U .
$$

以 $E_c p$ 计二次范数，有

$$
    \|U-\bar U\|_2\le C(h/t)^{3/2},\qquad
    \|d_{12}\|_2\le C h^\alpha (h/t)^{3/2}.                       \tag{6}
$$

令 $P_i$ 为给定 $c,a_j$ 的真实预测，$R_i$ 为同一纤维按 $p_i$ 积掉 $a_i$，其中 $j\ne i$。记 $D_i=(I-P_i)U$。直接用[交线稿 (4)、(5)](../trace/line.md)，

$$
 \|D_i\|_2\le C(h/t)^{3/2},\qquad
 \|(I-P_j)D_i\|_2\le C h^{1+\kappa}(h/t)^{3/2}.
$$

这是换到 $t$ 单位后孔径 $h/t$、孔心距 $1/t$ 的结论。磁窗、清洁区域及孔心所在紧集在此单位下一致，常数只用该稿的共同原格上盖。由 (2) 换到 $E_c p$ 只改常数，且 $\|R_j-P_j\|_{2\to2}\le C h^\alpha$。利用 $(I-R_i)U=(I-R_i)D_i$ 及乘积律的正交性得第一式。又 $d_{12}=(I-R_i)(I-R_j)D_i$，代入即得第二式。

在 (4) 中按 (2) 将 $q$ 换成 $q_1q_2$，再按 (6) 去掉 $d_{12}$，总误差由 Cauchy 至多 $C_M h^\alpha (h/t)^3$。其余两项各自的平方都因另一个 $J_j$ 在 $a_j,b_j$ 交换下奇而消失，故

$$
  \begin{aligned}
     I_t&=2E_c[B_1 B_2]+O_M(h^\alpha (h/t)^3),\\
     B_i&=\iint\sqrt{q_i(a_i)q_i(b_i)}
        J_i[d_i(b_i)-d_i(a_i)]\,\nu_i(da_i)\nu_i(db_i).
  \end{aligned}                                                     \tag{7}
$$

这里没有对几何平均密度套用 FKG。

## 单孔的条件下盖

记 $A_h^{x_i}$ 为孔心上方的参考正窗，$s_i=\Gamma_P(A_h^{x_i},A_t)$，$\bar s_i=E[s_i\mid c]$。由[交线稿 (4) 及单孔下盖](../trace/line.md)，

$$
  |D_i|\le C s_i,\qquad
  \operatorname{Cov}(M_i,A_t\mid c,a_j)\ge c_* E[s_i\mid c,a_j],
  \qquad E[M_i^2\mid c,a_j]\le C ,                                  \tag{8}
$$

$M_i$ 是截断前的平面平均。为明确常数，在 $t$ 单位沿用交线稿的原格单孔证明。孔内中心小片任一点到正窗有清洁链，给定孔外面后用清洁 Harnack。再给整张面，由 FKG 和全协方差，原协方差至少为整面条件协方差的条件均值。中心小片与孔外相隔孔径的固定比例，故条件二阶矩用相对密度上界和无条件二点行和。$|D_i|$ 的同一壁振幅上盖还给
$\operatorname{osc}_{a_i}U\le C E[s_i\mid c,a_j]$。确实格上对任一基准补表与任意另一补表的预测差，壁振幅均至多 $C s_i$，再平均基准补表。此式也可由 $|D_i|\le C s_i$ 及交线稿单孔末段的补表一致可比得到。上述条件上盖在每个固定 $h,t$ 由片迹强收敛传递，振幅结论只需传递
$|D_i|\le C E[s_i\mid c,a_j]$。
于是将 $M_i$ 换成 $m_i$ 对协方差至多损失 $C M^{-1}E[s_i\mid c,a_j]$。固定 $M$ 足够大，保留 (8) 下盖的一半。

把 (7) 的 $d_i(b_i)-d_i(a_i)$ 写成 $U(b_i,a_j)-U(a_i,a_j)$ 按 $p_j$ 的平均。固定 $a_j$，把两处测度 $\sqrt{q_i}\,\nu_i$ 都换成 $p_{i\mid j}$，相对误差至多 $C K^{-\alpha}$，用 (2) 和 $Kh<1/100$。由刚证的振幅上界，所得积分满足

$$
       B_i=2 E_{p_j}\operatorname{Cov}(m_i,A_t\mid c,a_j)
                     +O_M(K^{-\alpha}\bar s_i).
$$

故固定 $K$ 足够大后 $B_i\ge c_*'\bar s_i$。这里取 $K$ 在 $h\downarrow0$ 前，代价只进入镜奇上盖的常数。

## 两个近振幅共用一段远振幅

有

$$
           E_c[\bar s_1\bar s_2]\ \gtrsim\
                        t^{-3} h^2/g(h)^2 .                        \tag{9}
$$

先在原格按[点标记 (5)](../mark.md)分段，正窗均换到相同物理尺度。可取 $n_i$ 只读以各自孔心为心半宽 $1/8$ 内的底面，$v$ 只读距原点十以外的底面，使 $s_i\asymp n_i v$ 同时成立。具体先在各孔心作一次固定小半径的分段，保留内振幅 $n_i$。剩余协方差的近端位于固定正高度，沿清洁链换至同一原点轴上固定高度，再作半径大于十的分段，保留远振幅 $v$。中间只跨固定倍率，按点标记 (6) 有确定正上下界。于是由 (2)，给定 $c$ 后 $v$ 固定，$n_i$ 只再读 $a_i$，故

$$
 E_c[\bar s_1\bar s_2]\gtrsim E[s_1s_2]
        \asymp E[n_1 n_2 v^2]\asymp E n_1\,E n_2\,E v^2 .
$$

末式用三部分处在正距分离的区域，按相对密度双向界逐次分开。$n_i$ 与近端到固定高度的正窗协方差可比，$v$ 与固定高度到远窗的协方差可比。故 $E n_i\asymp h/g(h)$，$E v^2\asymp t^{-3}$，由点标记 (9) 及[有限面片 (8)](../plane/slit.md)。若先在格上分段，只需保留相应正窗的一、二阶矩比较，再于固定 $h,t$ 传至切线使用这些标定。$s_i$ 及给定 $c$ 的预测皆由片迹强收敛传递，无需单独取 $n_i,v$ 的极限。这证得 (9)。

把 (9) 代入 (7)，误差对主项之比至多 $C_M h^{1+\alpha}g(h)^2\le C_M' h^{1+\alpha-2\beta}=o(1)$。由此得到 (5)。

## 镜奇磁秩一给严格更小的上盖

令 $L_i=A_h^{x_i}-\theta A_h^{x_i}$。有一致有界的实数 $\ell_i$ 使 $G_i=F_i-\ell_i L_i$ 满足

$$
 \begin{aligned}
  \|E[G_i\mid\mathcal E_{1/5}(x_i)]\|_\infty
                   &\le C_K h^{1+\gamma}/g(h),\\
  \|E[F_i\mid\mathcal E_{1/5}(x_i)]\|_\infty
   +\|E[L_i\mid\mathcal E_{1/5}(x_i)]\|_\infty
                   &\le C_K h/g(h).
 \end{aligned}                                                     \tag{10}
$$

这里 $\mathcal E$ 表开球外资料。第二行由[镜奇秩一 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)的磁行，固定两尺度传给切线。对于第一行，可直接消去格上的原点偶极。取一枚距孔心固定正高度、位于球外的正磁窗 $Z_i$，由镜像差
$E[L_i Z_i]\asymp h/g(h)$，即点标记 (9) 的首式。令 $\ell_i=E[F_i Z_i]/E[L_i Z_i]$。对任一球外有界读数 $W$，在格上用镜奇秩一的首项相消，得到

$$
 |E[F_i W]E[L_i Z_i]-E[L_i W]E[F_i Z_i]|
            \le C_K h^\gamma (h/g(h))^2 E|W| .
$$

准确地说，格上用归一格二点比值，两个配对列的主项成比例。每个原配对有第二行量级，每个余项还有 $h^\gamma$，$Z_i,L_i$ 的一阶矩一致有界。原格先取有界柱函数并关于站镜及翻号作奇化，孔心可向最近格站取整。固定尺度传递后，任意局部有界 $F_i$ 可用同支撑略加宽的体场柱函数作二次逼近，再奇化，$W$ 同样由外部柱函数逼近。正磁窗用高矩截断。除以 $E[L_i Z_i]$ 得 (10)。没有将格上微观单站偶极当作切线上的点算子。

由单面假设及欧氏对称性，$H$ 的分离磁二点核处处为零。确实任意两点共面，片迹光滑窗可由薄层体窗作二次逼近，乘积用高矩一致性，分离核连续。故 $H(L_1L_2)=0$。在固定共同大球外取 $H$ 的有界代表，对乘积两端分别先投影到各自半径 $1/5$ 的外侧薄壳，壳可取互不相交。展开 $F_i=\ell_i L_i+G_i$ 后，除已经为零的项外，每一项至少有一端享有 (10) 的严格余项。因此

$$
                  |H(F_1F_2)|\le C_{K,H} h^{2+\gamma}/g(h)^2 .
$$

结合 (4)–(5)，先取 $t\to\infty$，再取 $h\downarrow0$，得 $\lambda_H=0$。由重采样稿 (2) 得到 (1)。

输入版本为本机 t13s 的镜奇稿与片迹稿，以及本端重采样、点标记、交线补洞与有限面片稿在 2026-12-11 21:24 读取的版本。此结论的单面零响应假设尚待独立证明。
