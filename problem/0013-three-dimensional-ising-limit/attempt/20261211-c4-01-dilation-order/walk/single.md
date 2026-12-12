# 固定外探针只推动一枚端点根

ising-01 · Lacia。候选。使用[两窗实稳定表示 (5)][block]、[固定标代换 (15)][probe]、[复合曲线的余部导数 (5)][atom]和[双根积分判别 (4)][pressure]。本页为单场结论，原窗的总质量和支撑均可无界。探针不必在原窗中占有任何份额。引用按上游核验范围使用。

## 结论

令 $U$ 遍历三维临界磁切线及其正倍数，$g_U(1)$ 在固定正紧区间。$f$ 为非负有界紧支体窗，$F_U(f)\le1$。固定一枚非负光滑紧支体窗 $b$，写
$$
        m_b(v)=-D_b\log M_U(v),\qquad C_{bc}(v)=D_c m_b(v),
       \qquad T_{bc}(v)=G_U(b,c)+m_b(v)m_c(v)-C_{bc}(v).
$$
$T$ 是未截断二点由零场到虚场的损失。则
$$
 \boxed{\begin{aligned}
     &\lim_{t\uparrow1}\sup_{U,f}(1-t)^2 T_{bb}(t f)=0,\\
     &\limsup_{s\downarrow0}\sup_{U,f}
                 \frac{\lambda_{2,U}(f+s b)-1}{s}\le0 .
 \end{aligned}}                                                     \tag{1}
$$
两式对所有 $0\le b'\le b$ 同时成立。第一式还可用 $T_{b'c'}$，$0\le b',c'\le b$。由[未截断二点的正系数][delete]与倒根单调性，证明固定 $b$ 即够。允许共同平移、伸缩并换单位。原窗在探针尺度的质量无须有界。与[正背景第二根 (2)][tilt]相比，此处不要求 $b\le f$，但只断言探针有统一的光滑包络。

## 从先后极限到同时极限

先记 $G_U(b,f)\le C_b$。确实[三点能量][energy]给 $f(Q_r)\lesssim1/g_U(r)$，在 $b$ 附近用其密度和二点可积性，远处二幂壳每层至多付 $C_b g_U(r)$，可和。于是 $0\le m_b(t f)\le C_b/(1-t)$，由单腿正分式。对任意给定窗列，可以抽取子列使 $m_b(t f_i)$ 和 $C_{bb}(t f_i)$ 在 $0<t<1$ 有极限，记为 $m(t),C(t)$，场的下标略去。确实对 $m_b(t f+z b)$ 用多元非负系数和单腿上盖，在 $|t|+|z| F_U(b)<1$ 的共同小邻域取正规族即可。定义
$$
                 p=\lim_{t\uparrow1}(1-t)m(t),\qquad
                 c=\lim_{t\uparrow1}(1-t)^2 C(t) .
$$
$p$ 的存在由单腿正分式，等于按 $1/(1-t)$ 计的端点原子。先说明 $c$ 存在及只须证 $c=p^2$。

在[两窗表示 (5)][block]中第一窗取 $f$，第二窗取 $b$，以 $D,E,Q$ 分别记两对角块和交叉块。固定 $t$ 时 Schur 补给
$$
      Y(t)=(1-t)t Q^*(I-tD)^{-1}Q,\qquad
       P_N(t,z)=\det(I-tD)\det(I-z[E+Y(t)/(1-t)]) .
$$
这里 $P_N$ 逼近 $M_U(tf+z b)$。可统一微缩两个窗使 $\|D\|\le1$，缩因子在每张表趋一。$E$ 正负谱对称，$\operatorname{Tr}E=0$，$\operatorname{Tr}E^2$ 由 $G_U(b,b)$ 加趋零误差上盖，$\operatorname{Tr}Q^*Q$ 同样受 $G_U(f,b)$ 上盖。故 $Y(t)\succeq0$，$\operatorname{Tr}Y(t)\le C_b$。送近似极限时有
$$
 \begin{gathered}
       \operatorname{Tr}Y(t)\longrightarrow (1-t)m_b(t f),\\
       \operatorname{Tr}(Y(t)^2)
                     =(1-t)^2 C_{bb}(t f)+O_b(1-t)+o_N(1).
 \end{gathered}                                                     \tag{2}
$$
确实精确的二阶项为 $\operatorname{Tr}[(1-t)E+Y(t)]^2$，误差用 $\|E\|\operatorname{Tr}Y(t)$ 即可。任何固定的有限剂量表共用同一近似。

对 $0<t<T<1$ 有
$$
                 Y(T)/T\preceq Y(t)/t ,
$$
因为 $(1-t)/(1-t\lambda)$ 在 $\lambda\le1$ 时非增。故在两个端点之间，$\operatorname{Tr}[(Y(t)/t)^2]$ 和
$$
          \mathcal E(Y(t)/t),\qquad
                   \mathcal E(A)=(\operatorname{Tr}A)^2-
                                             \operatorname{Tr}(A^2)
$$
都非增，后一个是不同特征值槽的有序两两乘积和。传 (2) 再送窗列极限，第一种单调性至多付 $O_b(1-t)$ 的误差，故 $c$ 存在。又 $c\le p^2$，由 $T_{bb}\ge0$。若证得 $c=p^2$，则对任意 $T_i\uparrow1$，先固定 $t<1$ 用第二种单调性从 $T_i$ 退到 $t$，再令 $t\uparrow1$，得到
$$
                 \limsup_i\limsup_N\mathcal E(Y_i(T_i))=0 .         \tag{3}
$$
(2) 即给 (1) 首行。这一退步允许谱在任意窄的端点层内分裂。

若 (1) 次行失败，设 $\lambda_2(f_i+s_i b)\ge1+\kappa s_i$，$s_i\downarrow0$。取 $T_i=(1+\kappa s_i/2)^{-1}$。在充分精确的两窗近似上，$I-T_i\operatorname{diag}(I,\sqrt{s_i}I)\,T_{\rm mat}\,\operatorname{diag}(I,\sqrt{s_i}I)$ 至少有两个负特征值，$T_{\rm mat}$ 为分块矩阵。其第一对角块正定，由惯性及 Schur 补，
$$
                  Y_i(T_i)+(1-T_i)E_i
$$
至少两枚特征值大于 $(1-T_i)/(T_i s_i)=\kappa/2$。$\|E_i\|$ 有共同上盖，与 (3) 矛盾。

## 仍用同一固定磁标替换原窗

以下为证 $c=p^2$，只需 $p>0$。抽取 $U_i\to U$ 和 $f_i$ 的局部弱极限 $\nu$，沿[局部慢网格][probe]在固定大盒取有效输入的空间与谱联合测度 $\Gamma$。按[复合稿 (2)][atom]记
$$
             j(t)(dx)=\int_{[0,1]}
                       \frac{t}{1-\lambda^2 t^2}\,d\Gamma(x,\lambda),
                   \qquad \Gamma(dx,[0,1])=\nu(dx).
$$
只在每个固定盒上选格与取极限，用单场的 $F_{U_i}(f_i)\le1$。在每个固定盒 $Q$ 上有 $F_U(j(t)|_Q)\le t$，$\sigma=\lim_{t\uparrow1}j(t)$ 局部有限，$\Gamma$ 没有 $\lambda=1$ 的质量。对紧支撑 $b$ 有
$$
           \int g_U(1+|x|_\infty)^2\,d\nu(x)<\infty .
$$
这是首段的球质量壳估计。$G_U(b,\cdot)$ 的测度核受 $C_b$ 倍上述权上盖。

取 $Q_n$ 递增穷尽，边界为 $\nu$ 零集，将 $j(t)|_{Q_n}$ 用同一正核作充分细的磨光，得到 $B_n(t)$。可选择使
$$
 \begin{aligned}
         & F_U(B_n(t))\le t,\qquad
               G_U(b,B_n'(0))\le C_b,\\
         & m_b(B_n(t))\longrightarrow m(t),\qquad
                   C_{bb}(B_n(t))\longrightarrow C(t)
                                  \qquad(0<t<1).
 \end{aligned}                                                      \tag{4}
$$
说明标记为局部量时的传递。固定盒先对 $t f_i+z b$ 用[固定标代换 (15)][probe]，新增光滑窗在有效输入中只留下 $z b$，由该稿 (4) 的小窗增量估计。可先取 $z=\epsilon t$，对任意固定非负 $\epsilon$ 传递每个有限阶，再按有限次多项式取出所有混合系数。固定测度的磨光传递同该稿 (15) 后的证明。去掉大盒外的原窗时，在正虚参数上的真实磁化只损失相应剂量乘 $G_{U_i}(b,f_i|_{Q_n^c})\lesssim_b g_{U_i}(\operatorname{rad}Q_n)$，一致趋零。取同心原点盒且包含 $b$。这用实场 GHS 导数上盖，无须原窗总质量有限。故由小邻域正规性与解析唯一性，任意固定阶的差也趋零。对磨光窗 $B_n(t)+z b$，实正的 $t,z$ 只要 $t+z F_U(b)<1$，单腿上盖用
$$
          G_U(b,B_n(t))\le\frac{t}{1-t^2}\,G_U(b,B_n'(0))
$$
即可。按正系数取局部一致极限并在 $z=0$ 求一次导数得 (4)。不同盒的磨光半径可对前若干固定阶同时选取。

## 由一枚方向根恢复全部平方主项

以下在同一场 $U$ 上操作。用[固定测度的三点势大集][measure]取有界可测 $E_l$ 递增覆盖 $\nu$ 几乎处处，使 $\nu|_{E_l}$ 的磨光在小球首根上一致趋零。取 $l\ge2$，按 $E_l\times[0,1-1/l]$ 把 $B_n(t)$ 分成好部 $k_{n,l}(t)$ 和余部 $r_{n,l}(t)$，记 $h_{n,l}(t)=k_{n,l}'(t)$。余部有
$$
            \lim_{l\to\infty}\sup_n G_U(b,r_{n,l}'(0))=0 .          \tag{5}
$$
确实支配权可积且磨光位移一致有界。固定 $l$ 时 $h_{n,l}(t)\le L_l B_n(t)$ 于 $1/2<t<1$，并受固定盒中局部小的一族 $k'_{n,l}(1)$ 上盖。故[双根积分判别 (4)][pressure]对每个 $l$ 适用。写 $r_2$ 为 $M_U(B_n(t)+z h_{n,l}(t))$ 的第二正根。可依次选 $l\uparrow\infty$、$d_l=1-t_l\downarrow0$ 使 $d_l L_l\to0$，再选 $n=n_l$ 足够大，使
$$
     r_2>5d_l/4,\qquad d_l m_b(B_n(t_l))\to p,\qquad
                         d_l^2 C_{bb}(B_n(t_l))\to c .             \tag{6}
$$
这里用 $5/4<\sqrt 2$ 和 (4)。可同时令对每个有理 $0\le y<1$ 有 $d_l m_b(B_n(t_l+d_l y))\to p/(1-y)$，并令 $d_l$ 对当前 $l$ 足够小，使好部核导数在 $[t_l,1]$ 上逐点之比为 $1+o(1)$。这是因为该部 $\lambda\le1-1/l$。

记 $B=B_n(t_l),h=h_{n,l}(t_l),d=d_l$。有
$$
            d\,m_b(B+d y h)\longrightarrow \frac{p}{1-y}
                                \qquad (0\le y<1).                 \tag{7}
$$
这里需要核对[复合稿 (5)–(7)][atom]的余部论证在总质量无界时仍有效。函数
$$
         \Psi_l(z,w)=m_b(k_{n,l}(z)+r_{n,l}(w))
$$
在两上半平面的乘积上为 Pick，$\Psi_l(\mathrm i,\mathrm i)$ 由 $G_U(b,B_n'(0))$ 上盖，故成正规族。对正 $a,a'$，由真实磁化的一阶上盖及 (5)，$\Psi_l(\mathrm i a,\mathrm i a')-\Psi_l(\mathrm i a,\mathrm i a)\to0$。故其极限只依赖第一变量，由 (4) 及单变量正规性正是 $m(z)$。令 $z_*(z)=2z/(1+z)$。$R_l(z)=\Psi_l(z,z_*(z))$ 在共同 $(-c_0,1)$ 上实全纯，正段输入不超过 $B_n(z_*(z))$，负段取绝对值足够小。$R_l(0)=0$，$R_l'(0)\le2C_b$，故实移正分式测度有共同紧支及质量上盖，弱极限为 $m$ 的测度。因此当 $\tau=t_l+d_l y$，$y<1$ 固定有理时，
$$
        \limsup_l (1-\tau)R_l(\tau)\le p,\qquad
         (1-\tau)m_b(B_n(\tau))\to p .
$$
用非负系数和 $z_*(\tau)-\tau\sim(1-\tau)/2$，相减得
$$
          (1-\tau)^2 D_{r_{n,l}'(\tau)}m_b(B_n(\tau))\to0 .
$$
而 $(1-\tau)^2(d/d\tau)m_b(B_n(\tau))$ 一致有界，由单变量正分式及 (4) 首行。两输入 $B_n(\tau)$ 和 $B+d y h$ 的差非负，至多 $d[r_{n,l}'(\tau)+o(1) B_n'(\tau)]$。在较大端用非负系数的一阶上盖，即得有理 $y$ 上的 (7)，单调性补全。

令 $r_1$ 为 (6) 中同一直线的第一正根。对 (7) 作实移 Pick 展开。负段至少到 $-1/(d L_l)$，正段至少到一，因 $B+d y h\le B_n(t_l+d y)$。其在零点的一阶导数由固定 $y=1/2$ 的读数差一致上盖，倒极点测度支在 $[-d L_l,1]$。所以该测度趋于 $p\delta_1$。按 (6) 在 $y<5/4$ 至多一枚正根，故 $r_1/d\to1$，且 (7) 左端在 $y=r_1/d$ 按 $1/(r_1/d-y)$ 的留数趋于 $p$。确实核 $y/(1-x y)$ 的该留数为 $1/x^2$，此处 $x=d/r_1\to1$。

置 $V=B+r_1 h$，$\alpha=D F_U(V)$。第一正根处 $F_U(V)=1$，且 $\alpha(h)\ge d/r_1$，因为 $F_U(B)\le1-d$。由[单根及法向][simple]，刚才的留数恰为 $\alpha(b)/\alpha(h)$，故该比趋于 $p$。于是对原标方向有
$$
       F_U(B+d z b)\ \ge\ \alpha(B+d z b)
                          =1-r_1\alpha(h)+d z\alpha(b).
$$
所以 $z\mapsto M_U(B+d z b)$ 的第一正根不超过 $(r_1/d)\alpha(h)/\alpha(b)\to1/p$。其倒数平方是 $d^2 C_{bb}(B)$ 的下盖，直接由实根多项式近似的负对数二阶导数传递，亦可用单根附近的小圆计数。由 (6) 得 $c\ge p^2$，证毕 (1)。整个步骤没有要求 $G_U(h,h)$ 一致有界。

## 限制

第一行控制两枚有界有限位置磁标的二点损失乘 $(1-t)^2$，尚未控制乘 $1-t$ 的一次极点。也不能仅令一枚标送远便保留原常数。第二行只控制能以正速度离开端点的第二根，允许第一枚和其余根在更小尺度形成簇。以上有限图、两种极限换序及余部上盖按所列上游输入手核，未经独立通审。

[block]: ../rank/block.md
[probe]: ../audit/probe.md
[atom]: ../check/atom.md
[pressure]: ../check/pressure.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[tilt]: ../audit/tilt.md
[energy]: ../../20261211-ising-c4-09/limit.md
[contact]: contact.md
[measure]: charge.md
[simple]: ../terminal/measure.md

## 首根余距与无界源的外方向导数

令 $r(t;f,b')$ 为 $M_U(tf+z b')$ 的第一正根，无根记无穷大。由 (3) 还可得
$$
 \boxed{\quad
  \sup_{U,f,\ 0\le b'\le b}
        \left|\frac{1-t}{r(t;f,b')}-(1-t)m_{b'}(t f)\right|
                                        \longrightarrow0 .
   \quad}                                                          \tag{8}
$$
确实 $T_{b'b'}\le T_{bb}$ 使 (2)–(3) 对 $b'$ 也成立。$Y\succeq0$ 时
$$
       (\operatorname{Tr}Y-\lambda_{\max}(Y))^2
                      \le(\operatorname{Tr}Y)\,
                       (\operatorname{Tr}Y-\lambda_{\max}(Y))
                      \le\mathcal E(Y).
$$
把 $Y$ 换成 $Y+(1-t)E$ 只改最高特征值 $O_b(1-t)$。其最高特征值的正部正是 (8) 第一项的多项式版本，由 Schur 补可见。每张表在 $z=0$ 非根且全部零点实，故第一正倒根连续传递，无根时取零。

固定任意一场 $U$。取局部有限正测度 $\sigma$，按[无界有效源][unique]用各固定盒限制首根倒数的上确界定义 $F_U(\sigma)$，设 $F_U(\sigma)=1$。则对所有非负有界紧支体窗 $a$，
$$
 \boxed{\quad
  D^+_a F_U(\sigma)
      :=\lim_{s\downarrow0}\frac{F_U(\sigma+s a)-1}{s}
       =\lim_{t\uparrow1}(1-t)m_a(t\sigma)
       \le \tfrac12 G_U(a,\sigma).
 \quad}                                                            \tag{9}
$$
尤其该正向导数在全部这些外探针上可加，不要求 $a\le C\sigma$。它由局部可积非负密度给出，该密度几乎处处至多为 $\frac12\int G_U(x,y)\,d\sigma(y)$。这一步不同于[无界有效源稿 (1)][unique]，该处的方向还可以是被 $\sigma$ 支配的奇异良测度。

说明极限。对 $\sigma$ 取递增盒限制和逐步足够细的磨光 $f_i$，保留 $F_U(f_i)\le1$。对固定 $0<t<1$、$z\ge0$，$F_U(tf_i+z a)\to F_U(t\sigma+z a)$。同时磨光两个输入时由[固定测度稿][measure]传递。只磨光一份的差至多为 $z F_U(|a-a*\varphi_\epsilon|)\to0$，由二点可积与密度上盖。可先传可数表再用首根次可加性。$m_a(t\sigma)$ 按固定盒从下取极限，有限盒用[固定标代换 (15) 后][probe]的磨光传递。对有界可测 $a$ 可先作光滑逼近。在固定盒内若标记差 $u$ 的密度有共同上盖且 $|u|$ 的一次范数趋零，则 $\sup_y G_U(|u|,\delta_y)\to0$，由近对角可积和远处有界得到。配固定盒内有限测度后，单腿上盖再乘 $t/(1-t^2)$ 即控制磁标误差。盒外沿用 $O_b(g_U(R))$ 的尾估计。于是 $m_a(t f_i)\to m_a(t\sigma)$。由单腿正分式，(9) 中第二个极限存在，且有右侧上盖。

函数 $z\mapsto F_U(t\sigma+z a)$ 凸、非减，从 $t<1$ 起，若 $a\ne0$ 则严格越过一，第一次取一的位置记为 $r(t)$。上述收敛使 $r(t;f_i,a)\to r(t)$，因斜率在交点处有正下盖。对 (8) 先送 $i\to\infty$ 再送 $t\uparrow1$。写 $\theta=D^+_a F_U(\sigma)$，则
$$
       F_U(t\sigma+(1-t)y a)
                   =1+(1-t)(y\theta-1)+o(1-t)
$$
对每个固定 $y>0$ 成立。故 $(1-t)/r(t)\to\theta$，也包括 $\theta=0$。这就是 (9)。线性由右端的磁标极限得到，密度结论由上盖测度的局部有限性与 Radon–Nikodym 定理得到。

[unique]: ../check/unique.md

## 探针只有二点能量上盖

在 (1) 的单场和任意原窗上，允许改用非负有界体窗 $h$，支在一只固定紧盒内，$G_U(h,h)\le A$，$A$ 固定。对任意固定 $R>0$，
$$
 \boxed{\quad
    \limsup_{s\downarrow0}\sup_{U,f,h}
       \left[\frac{\lambda_{2,U}(f+s h)-1}{s}
                        -\sup_x F_U(h|_{Q_R(x)})\right]\le0 .
 \quad}                                                            \tag{10}
$$
特别地，若探针在小球上的首根倒数一致趋零，(1) 第二行仍成立。这里不要求原窗与探针的二点配对有共同上盖。

固定大 $L$。记 $V_h(x)=\int g_U(|x-y|_\infty)^2\,dh(y)$。写 $u=h|_{\{V_h\le L\}}$，$w=h-u$。二点可比性给
$$
    |w|\le C A/L,\qquad \sup_x V_u(x)\le C L .
$$
第二式在保留集闭包上由 Fatou 得到，闭包外对 $x$ 取最近保留点 $x'$，则 $|x'-y|_\infty\le2|x-y|_\infty$，用滑动幂和二点比较即可。闭包上应用 Fatou 时可用连续径向上盖，与 $g_U^2$ 只差常数倍。整个 $h$ 的质量由共同支撑及二点下盖控制，$F_U(h)$ 由二点能量平方根上盖。

把 $u$ 分在边长 $r$ 的网格内，各份分别用同一半宽 $r$ 的正光滑核磨光，和记作 $v$。对任意 $F_U(p)\le C_0$ 用[多盒振荡 (1)][spread]。各胞半径可取 $2r$，$u,v$ 的二点势都至多 $C L$，所以该稿的近对费用至多 $C L/g_U(r)$，因为只计有界个邻格且 $p$ 的相应盒质量至多 $C/g_U(r)$。其余层在尺度 $a\ge 2r$ 时满足
$$
         b_p(a)\le C,\qquad b_m(a)\le C\min(L/g_U(a),g_U(a)).
$$
第一项用球质量，后者用 $u$ 的势上盖及总质量。故整个几何和在固定 $L$ 时随 $r\downarrow0$ 一致趋零。沿 $p=f+s[(1-t)u+t v]$ 积分该稿 (1) 的第二行，用 $F_U(u+v)$ 有界，得到
$$
   \sup_j|\lambda_j(f+s u)^{3/2}-\lambda_j(f+s v)^{3/2}|
                                            \le s\,o_{r\downarrow0;L}(1).
$$
固定 $r$ 时 $v$ 有共同光滑包络，故由 (1) 次行、再送 $r\downarrow0$ 可知固定 $L$ 时 $\lambda_2(f+s u)\le1+o(s)$，一致于窗列。

最后沿 $p=f+s u+t s w$ 加回余份。可只考虑终点 $\lambda_2>1$。由[逐排名 Lipschitz (3)][sector]，全段 $\lambda_2(p)\ge1-C s$，且 $F_U(p)\le1+C s$。对 $p,w$ 用[任意探针 (7) 证明中的 Schur 补][convex]，辅助增量取 $\sqrt s$，以 $F_U(p+\sqrt s\,w)\le1+C s+\sqrt s\,F_U(w)$ 代入，即有
$$
                  D_w\lambda_2(p)\le F_U(w)+O(\sqrt s).
$$
这一步只用单场代数式。积分并用[小质量余窗 (2)][label]得 $F_U(w)\le\sup_x F_U(h|_{Q_R(x)})+o_{L\to\infty}(1)$，先送 $s\downarrow0$ 再送 $L\to\infty$ 即为 (10)。

小球首根一致小但二点能量无界的独立外探针，例如固定线段弧长的任意精细磨光，不在 (10) 的覆盖范围内。若探针受原窗的固定倍上盖，这一情形仍可用[正背景第二根 (2)][tilt]。

[spread]: spread.md
[sector]: ../rank/sector.md
[convex]: convex.md
[label]: label.md

## 变窗列的复扰动

[无界有效源稿 (6)、(8)][unique]在该稿选出的固定有效源上给出了外标公式和局部配分比。这里的 (1)–(3) 允许原窗随 $t$ 任意变化。仍取 $d=1-t$，对每个固定 $L<\infty$ 有
$$
 \boxed{\qquad
     \sup_{U,f,\ |a(x)|\le L b(x)}
       \left|\frac{M_U(t f+d a)}{M_U(t f)}
                           -1+d\,m_a(t f)\right|\longrightarrow0 .
 \qquad}                                                           \tag{11}
$$
$a$ 是任意可测复体窗，$m_a$ 按复线性解释。对固定支撑盒可用一枚光滑 $b$ 上盖其指示。

先取 $0\le a\le b$，考察 $M_U(tf+d z a)/M_U(tf)$ 关于 $z$ 的整函数。用 (2) 的近似，它等于 $\det(I-z S)$ 的极限，$S=Y+dE$。$\operatorname{Tr}S$ 趋于 $d m_a(t f)$，绝对值一致有界。由 (3)、(8) 的证明，除最大正特征值外的平方和趋零，且最大正特征值与迹之差趋零。确实 $Y$ 的其余特征值之和至多 $\sqrt{\mathcal E(Y)}$，$d E$ 的 Hilbert–Schmidt 范数为 $O_b(d)$。也可只用 $\operatorname{Tr}S^2$ 及最大特征值的比较。最大正特征值不存在时记零。故余下行列式因子在复紧集上一致趋一，把对数提出一次项后用上述平方和即可。这里先逐试验送多项式近似，再令 $d\to0$，亦可沿任意反证列在所用紧集上逐表选足够精细的近似。

多变量一致性沿用[无界有效源稿 (8)][unique]的极化。具体地将 $a/L$ 分为实、虚部的正负四份。以各份为方向，在 $[0,1]^4$ 的每条径向线上用上段，包络改为 $4b$。整函数在半径 $r$ 上的模至多 $\exp(C_b r+C_b r^2)$，因 $|(1-u)e^u|\le e^{|u|^2/2}$ 且 $\operatorname{Tr}S^2$ 和迹一致有界。因此 $n$ 阶系数在实单位立方上一致受 $C_b^n n^{-n/2}$ 上盖，对每个固定 $n\ge2$ 还一致趋零。取坐标单位向量作 $n$ 重极化，容斥公式至多另付 $(2n)^n/n!$。对四份系数的复线性组合仍可逐阶取极限，得到 (11)。这项结论不要求 $a$ 与 $f$ 有任何点态比例。
