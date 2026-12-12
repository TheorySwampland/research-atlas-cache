# 任意固定阶的分离记录导数

固定实际磁切线。沿用[累积量与通量 (1)–(8)](tensor.md)、[小时条件矩 (1)、(5)](clock.md)、[紧片加权 (1)–(4)](localized.md)、[能带 (1)–(5)][weight]的候选输入。记 $E_N=\mathbf1_{[0,N]}(A)$，$N\ge1$，$P_s=e^{-sA}$，$0<s\le1$，$\rho=3-2p\in(0,1)$。$m$ 是非负整数，$S$ 有 $m$ 个指标。$C_S$ 采用[累积量稿 (1)、(6)](tensor.md)的互离核，$C_\varnothing u=u$。各片互离，至多一片可无界，边界可取面积零。记这些片的积为 $Q$，
$$
       \Gamma_Q(u)=\int_Q |C_Su|^2\,dM_S,\qquad
       \|C_Su\|_Q^2=E_\pi\Gamma_Q(u) .
$$

## 结论

在每组上述片上有
$$
 \boxed{\begin{aligned}
       \|C_S P_s v\|_Q &\le C_Q s^{-m/2}\|v\|_2,\\
       \|C_S E_N v\|_Q &\le C_Q N^{m/2}\|v\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
另取实光滑紧支 $f$，与 $S$ 的各片互离，这里 $S$ 的各片均有界。则
$$
 \boxed{\begin{aligned}
   \|C_S L_f E_N v\|_Q+\|T_{f,S}(E_N v)\|_Q
          &\le C_{Q,f} N^{1+m/2}\|v\|_2,\\
   \|R_{f,S}(E_N v)\|_Q
          &\le C_{Q,f,\nu} N^{m/2+\rho+\nu}\|v\|_2\qquad(\nu>0).
 \end{aligned}}                                                     \tag{2}
$$
$T_{f,S}=C_S L_f+2R_{f,S}$，按[累积量稿 (2)](tensor.md)。第二行也允许 $f$ 在无穷远为常数。替换 $E_N$ 为 $P_s$、$N$ 为 $1/s$ 仍成立。弱导数由[该稿 (6)](tensor.md)唯一规定。$m\ge3$ 时 (2) 不要求 $L_f E_N v\in\operatorname{Dom} A^{m/2}$。没有给出来到碰撞位置的常数。

## 转移低阶的条件矩

设已知 (1) 到阶 $m$。对 $j\le m$ 的一组互离片仍记为 $Q$。若允许的无界位置是 $x$，定义
$$
      \Gamma_Q^\flat(u)=\int_Q |C_Su|^2 (1+|x|)^{-2}\,dM_S
                 \quad (|S|=j).
$$
各片均有界时直接取 $\Gamma_Q^\flat=\Gamma_Q$。对任意非负真面读数 $W$，任意 $\nu>0$，有某个充分大的有限 $q$，使
$$
  \boxed{\qquad
       E_\pi[W\Gamma_Q^\flat(P_s v)]
         \le C_{Q,\nu}s^{-j-\nu}\|P_s W^q\|_\infty^{1/q}\|v\|_2^2 .
  \qquad}                                                          \tag{3}
$$
$j=0$ 用 $|P_s v|^2\le P_s|v|^2$ 和自伴性。其余先取 $v$ 有界紧支面读数。在每片按边长 $c s$ 的网格覆盖，$c$ 依最小间隙充分小。对 $y_i$ 所在的小片 $B_i$，$H_{B_i}$ 取宽度和高度同阶的标准正磁窗，$h_{B_i}=Du_{H_{B_i}}$。逐记录有
$$
             |C_S(P_s v)|\le C_Q (P_s|v|)\prod_{i\in S}h_{B_i}(y_i).
                                                                    \tag{4}
$$
确实在有限磁宽度上，将各根投到半宽 $c' s$ 的侧顶壁，$c'$ 充分小，包住各自网格片，有界远端在高度 $s$。在条件累积量中各根均可减常数，所得每项用对应预测振幅乘积与 $P_s|v|$ 上盖。振幅和与 $H_{B_i}$ 的条件协方差可比，除以各自参考分母即得 (4)，同[紧片加权 (3)](localized.md)。常数对自由位置的网格片一致。固定网格及高度先传原格，再送短窗宽度到零。

若自由位置在半径 $R\ge1$ 圆盘内，网格片组数至多 $C_Q R^2s^{-2j}$。由[紧片加权 (4)](localized.md)对各片质量及条件 Hölder，
$$
      \Gamma_{Q\cap\{|x|\le R\}}(P_s v)
          \le C(P_s |v|^2) Z,\qquad
               \|P_s Z^l\|_\infty^{1/l}\le C_{Q,l} R^2 s^{-3j}.
$$
$Z$ 取各片组的 $\prod M^{H_{B_i}}(B_i)$ 之和。全有界时取 $R=1$，常数依赖各片。用 $\Gamma\,d\pi$ 上的 Hölder，先在只取 $R$ 截断的区域上得到
$$
  E_\pi(W\Gamma)
      \le (E\Gamma)^{1-1/l}(E[W^l\Gamma])^{1/l}
      \le C_{Q,l} R^{2/l}s^{-j-2j/l}\|P_s W^{2l}\|_\infty^{1/(2l)}
                                                           \|v\|_2^2 .
$$
第一因子只用已有的 (1)。取 $l$ 充分大，按二幂 $R$ 乘 $R^{-2}$ 后求和得 (3)。与自由位置无关的片始终在固定紧集上。可先截断 $W$，再将有界面柱的估计传至二次空间。

用到的两种 $W$ 为
$$
       M_*=\int (1+|x|)^2 M(dx),\qquad
       J_U=\sup_{y\in U}\int_U |x-y|^2 k(x,y)\, M(dx)
$$
及其固定次幂，$U$ 为固定紧片。两者的条件 $q$ 次范数均至多 $C_q s^{-\rho}$。第一种由[小时矩 (1)](clock.md)。第二种在 $|x-y|\asymp d\le1$ 用[能带稿 (3)–(4) 后的片参考][weight]，$k(x,y)\lesssim h_B(x)^2$，$B$ 含该对，边长与 $d$ 同阶。该档至多 $C d^2\max_B M^{H_B}(B)$。用任意高条件矩对 $O_U(d^{-2})$ 片取并界，得 $C_{q,\sigma}d^{1-\sigma}\max(1,d/s)^\rho$，$0<\sigma<1$。二幂可和，余档用 $C_U M_*$。亦可直接用这一可数片上盖代替 $J_U$。

若 $S$ 为 $j$ 个固定互离紧片，$j\le m$，$f$ 与它们互离，允许在无穷远为常数。对 (2) 的修正项中 $|R|=r\ge1$ 的一项，$K_{Rx}$ 一致有界，见[累积量稿 (1) 后](tensor.md)。Cauchy 给
$$
       \int_Q\left|\int f(x)K_{Rx}C_{(S\setminus R)x}u\,M(dx)\right|^2 dM_S
                     \le C M_*^{\,r+1}\Gamma_{Q'}^\flat(u),
$$
$Q'$ 有 $j-r+1$ 个位置，新位置 $x$ 取 $f$ 的支撑。在 $x$ 上用一份 $(1+|x|)^2$ 付出 $\flat$ 权，另外 $r$ 份质量来自去掉的根。因 $j-r+1\le m$，(3) 给出的平方范数费用为
$$
      C s^{-(j-r+1)-(r+1)\rho-\nu}\|v\|_2^2,\qquad u=P_s v .
$$
由 $\rho<1$，最坏为 $r=1$，故已有
$$
               \|R_{f,S}(P_s v)\|_Q
                         \le C_{\nu} s^{-j/2-\rho-\nu}\|v\|_2 .     \tag{5}
$$
空集的修正项为零。

## 保留一份局部平方

这一节 $f$ 取一枚光滑平方，在光滑平方 $h$ 的支撑附近为一，$0\le h\le1$。两支撑都在紧片 $U$ 内。对 $v\in\operatorname{Dom} A$，
$$
 \boxed{\quad
      \Re\langle L_h v,L_f v\rangle
             \ge \tfrac12\|L_h v\|_2^2
                         - C E_\pi\!\left[J_U\int_U |D_xv|^2M(dx)\right].
 \quad}                                                            \tag{6}
$$
令 $p_0^2=h,\ q_0^2=f-h/2$，均取光滑实根。第二根可将 $f$ 的光滑根乘 $\sqrt{1-h/2}$。写 $b_x=D_x v$，$c_{xy}=D_y b_x+c_H(x,y)b_x$。由[联合闭型 (1)–(2)][form] 和[两位置稿 (4) 的入域证明][boost]有精确式
$$
 \begin{aligned}
 &\Re\langle L_{p_0^2}v,L_{q_0^2}v\rangle-\|L_{p_0 q_0}v\|^2\\
 &\quad=\tfrac12 E_\pi\iint
        [p_0(x)q_0(y)-p_0(y)q_0(x)]^2
             \,[|c_{xy}|^2-2k(x,y)\Re(\bar b_x b_y)]\,M(dx)M(dy).
 \end{aligned}                                                       \tag{7}
$$
确实用 $\mathfrak h(a Dv,b Dv)-\langle d(a Dv),d(b Dv)\rangle/2$ 表两位置型。$d(aDv)_{xy}=(a(x)-a(y))c_{xy}$，记录微分和势在相减中消去。剩下的两个标量差都是括号中行列式的平方，跳项有负号。由[累积量稿末节](tensor.md)的谱段逼近，所取各位置乘子在型域内。也可先离开对角再取极限，列式在 $U\times U$ 外为零，在其内有 $C|x-y|$ 上盖。绝对积分由带权跳能、或 $J_U$ 项和 $\|D_y b_x\|_{L^2(\pi M M)}$ 控制。对 $k$ 项用 $2|b_x b_y|\le |b_x|^2+|b_y|^2$，丢掉两个非负平方，即得 (6)。

将 (6) 用于[累积量稿](tensor.md)的 $V_I^\ell(F)$，$I$ 是支撑与 $U$ 互离的根。以 $h_I$ 和各 $d_2(\ell_i)d^2 y_i$ 积分，再用该稿 (8) 得
$$
 \begin{split}
       \Re\langle T_{h,I}(u),T_{f,I}(u)\rangle_{I,h}
       \ge \tfrac12\|T_{h,I}(u)\|_{I,h}^2
                   -C E_\pi[J_U\Gamma_{Q_I\times U}(u)] .
 \end{split}                                                       \tag{8}
$$
这里 $Q_I$ 覆盖各根支撑，常数可包含位置权上盖。右侧误差的极限先固定 $F$，$D_x V_I^\ell/w_I$ 在互离片上有确定上界并一致收敛，质量及 $J_U$ 有任意固定矩，故可传。记号 $\|\cdot\|_{I,h}$ 只含 $I$ 的位置权。

## 归纳

阶零显然，阶一的 (1) 直接由 $D^*D=A$，且覆盖无界位置。阶零的 (2) 由[能带 (1)][weight]。现设 (1) 已到阶 $m\ge1$，先取 $u=P_s v$，$v$ 有界紧支，$\|v\|_2=1$。按 (1)，
$$
           \|C_S u\|_Q\le C s^{-m/2},\qquad
           \|C_S(Au)\|_Q\le C s^{-m/2-1}.
$$
第二式用 $P_{s/2} A P_{s/2}v$；所给弱导数和正高度代表的导数按[累积量稿 (6)](tensor.md)一致。

取 $S$ 为 $m$ 个互离紧片，$h_i$ 为各片的光滑平方位置权，值在 $[0,1]$。取[累积量稿 (4)](tensor.md)的分片 $f_i$ 亦为光滑平方，$0\le f_i\le1$，$f_0\ge0$。该式第一项用其 (3) 和本页 (5) 从下方估计实部，得到
$$
      E\int h_S f_0(x)|C_{Sx}u|^2 dM_S M(dx)
                              -C_\nu s^{-m-\rho-\nu}.
$$
第 $i$ 个局部项取 $I=S\setminus i$，把第二槽写作 $T_{f_i,I}(u)-2R_{f_i,I}(u)$。用本页 (8) 和一次 Young，实部至少
$$
          \tfrac14\|T_{h_i,I}(u)\|_{I,h}^2
             - C E_\pi[J_{U_i}\Gamma_{Q_I\times U_i}(u)]
             - C\|R_{f_i,I}(u)\|_{I,h}^2 .
$$
$U_i$ 取包含 $f_i$ 支撑、远离其余紧片的小邻域闭包。(3) 和 (5) 分别给两个误差 $C_\nu s^{-m-\rho-\nu}$ 与 $C_\nu s^{-(m-1)-2\rho-2\nu}$。取 $\nu<1-\rho$，由 $s\le1$ 得
$$
 \boxed{\quad
      E\int h_S f_0(x)|C_{Sx}u|^2 dM_S M(dx)
           + \sum_i\|T_{h_i,S\setminus i}(u)\|_{S\setminus i,h}^2
                              \le C s^{-m-1}.
 \quad}                                                            \tag{9}
$$

给定 $m+1$ 个片，最后一片允许无界。前 $m$ 片取稍大邻域、$h_i$ 在原片为一，令 $f_i$ 不碰最后一片。于是 $f_0$ 在最后一片为一，得 (1) 到阶 $m+1$。取 (9) 第二项则得阶 $m-1$ 的 (2)，因为任意实光滑紧支权为稍大邻域内有限个光滑平方的线性组合，且 $T$ 与 $R$ 对该权线性。归纳闭合。这里每次只用更低阶或已经获得的同阶互离核，特别 (5) 中未提前使用新一阶估计。

最后用有界紧支面柱在 $L^2(\pi)$ 的逼近和 $E_N=P_{1/N} e^{A/N} E_N$ 传递。$L_f P_s$ 有界，(3)、(5) 给修正项收敛，各阶的弱导数仍由[累积量稿 (6)](tensor.md)确定。(1)–(2) 即证。同一逼近把该稿 (3)–(5) 的等式传到能带输入。其 (5) 中 $k$ 项的额外质量可用 (3) 的 $W=M_*$，因为两支撑互离。

[weight]: ../mirror/weight.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[boost]: ../mirror/boost.md
