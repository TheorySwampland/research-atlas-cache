# 两枚远隔高斯混合窗的首根曲率与复参数分支点

本端 ising-c4-01。候选。固定题目中的三维最近邻、单位耦合、精确临界、零场无限体积自由态。这里给出只用**整数**格宽分母的原格判据，不假定各条切线已有尺度律，不用 07 端消漂或不变测度。若全律不唯一，同一枚角度系数下，改变两窗共同宽度的对数时，合窗第一根的对数曲率必有任意预定对数幂的大峰，同时复化的对数宽度有逼近实轴的平方根分支点。幅度系数可以在一个固定开区间内几乎处处选取。尚未在原格排除此现象。

## 输入

采用 t13s 的[第一根恢复 (1)][recover]、[单根和正法向 (10)–(11)][simple]、[全尺度输入][basis]与[原格远端磁泛函 (2)–(3)][far]。两盒展开按 t13v [远端式 (1)–(4)][two]的原格证明，下面重述所需的一致性。各上游保留原核验范围。与本端[同阈值换序](../terminal/switch.md)的区别是本页将窗口尺度与两盒距离同时送大，微分只作用于各窗的宽度。允许比例漂移任意慢。

## 检测

取 $\psi(x)=e^{-|x|^2}$，$f$ 遍取[第一根稿][recover]的可数族，即有限个 $\psi$ 在有理单位球内平移后的正有理组合。记 $Y_R(f)=\sum_i f(i/R)\sigma_i$，$a_R^2=E Y_R(\psi)^2$，$X_R=Y_R/a_R$，$R>0$。令 $y_R(f)$ 为 $Y_R(f)$ 的首个正特征根。置
$$
          r(s)=y_{e^s}(\psi)/y_{e^s}(f).
$$
选定 $B>8$，取 $R\ge3$ 整数，在每次试验中固定
$$
         s_R=\log R,\qquad L_R=\lfloor R s_R^B\rfloor,\qquad
         f_t(x)= f(e^{-t}x),\quad \psi_t(x)=\psi(e^{-t}x).
$$
若用保质量的共同因子，下面对数二阶导数相同。固定 $q>0$，定义
$$
 \begin{aligned}
  U_R(t)&=X_R(f_t),&
  V_R(t)&=\frac q{a_R}\sum_i
                   \psi_t((i-L_R e_1)/R)\sigma_i ,\\
  P_R(t,z)&= E\exp\{i z (U_R(t)+V_R(t))\}.
 \end{aligned}                                                      \tag{1}
$$
实 $t$ 时 $\zeta_R(t)$ 是 $P_R(t,\cdot)$ 的第一正根。$R$ 充分大时该根在 $t=0$ 附近单纯，证明见下文。读数
$$
                       C_R(f,q)=-(\log\zeta_R)''(0)
$$
对两窗共同磁单位不变。复 $t$ 在固定小圆盘内用 Gaussian 的整延拓，$|x|^2$ 取双线性平方。

**二择。**

* 若 $r(s)\to r_*$，则对每个 $q\ne r_*$，$C_R(f,q)$ 一致有界。不存在 $R\to\infty,t_R\to0,z_R-\zeta_R(0)\to0$ 使 $P_R(t_R,z_R)=\partial_zP_R(t_R,z_R)=0$。
* 若 $r_-=\liminf r<\limsup r=r_+$，则对几乎每个 $q\in(r_-,r_+)$，存在一列整数 $R\to\infty$，使
$$
  \boxed{\begin{aligned}
       C_R(f,q)&\ge c\,s_R^{B/2-4},\\
       P_R(t_R,z_R)&=\partial_zP_R(t_R,z_R)=0,\qquad
         (\partial_tP_R)(t_R,z_R)(\partial_{zz}P_R)(t_R,z_R)\ne0,\\
       |t_R|&\le C s_R^{2-B/2},\quad
       |z_R-\zeta_R(0)|\le C s_R^{2-B/2},\quad
                              \Im t_R>0 .
  \end{aligned}}                                                    \tag{2}
$$
    另有共轭分支点。两处均交换第一和第二根。在上述实宽邻域内，$\zeta_R(t)$ 这一解析芽的 Taylor 收敛半径因此至多 $C s_R^{2-B/2}$。

于是 C 等价于对每个 $f$、几乎每个正 $q$ 有 $\limsup_R C_R(f,q)/s_R^{B/2-4}\le0$。也等价于对每个 $f$、几乎每个正 $q$，没有趋于第一根和实宽的上述复重根列。甚至只要每个 $f$ 各自能在每个正开区间内找一组正测度的 $q$ 满足任一排除条件。取 $B=16$ 时实曲率门槛为四次对数，复距离为负六次对数。这里只要求**一侧**实曲率上盖。由[首根恢复][recover]把所有 $r$ 的收敛换成全正实格距按高斯窗方差一的弱收敛和混合矩收敛，再用[换单位][units]的四阶矩下界即得完整 Comparator C。

## 两盒的一致展开

下面 $\ell$ 为原格远端磁荷的线性泛函，$g_l=\sqrt{G(l e_1)}$ 对整数 $l$。令
$$
 \begin{aligned}
  \varepsilon_R &= (R^3/a_R)\,g_{L_R},\\
  A_R(t,z)&=E e^{izX_R(f_t)},&
  H_R(t,z)&=(a_R/R^3)\ell(\sin(zX_R(f_t))),\\
  B_R(t,z)&=E e^{izX_R(q\psi_t)},&
  J_R(t,z)&=(a_R/R^3)\ell(\sin(zX_R(q\psi_t))).
 \end{aligned}
$$
$B_R(t,z)$ 的下标与距离指数 $B$ 无关。滑动幂给某 $1/2<\alpha\le\beta<3/4$，
$$
       c\,s_R^{-\beta B}\le\varepsilon_R\le C\,s_R^{-\alpha B}.
                                                                    \tag{3}
$$
对复 $t$ 在零的小邻域及复 $z$ 在任一固定紧集，四个函数一致有界且全纯，并且有
$$
       P_R=A_R B_R-\varepsilon_R^2\{H_R J_R+o(1)\}.                \tag{4}
$$
误差对更小复紧集上任意预定有限阶导数也为 $o(1)$。

具体地，复 $t$ 的小圆盘上两个缩放窗有共同的高斯尾界。Wick 和二点上盖给两份读数的有界实部、虚部指数矩。用半径 $lR$ 截断，一个固定端的 $\ell$ 范数乘 $a_R/R^3$ 至多 $C l^\beta$ 倍一次范数，故逐二幂壳误差按高斯尾求和。两端指数的乘积也一样可先截断。取 $d=L_R/R$，$l\asymp d^\delta$，$\delta>0$ 足够小。按[两盒稿原格证明][two]，两枚中心化指数各自在半径 $L_R/4$ 的外域上条件化。两盒内条件独立，主项为两枚各自的 $\ell$ 乘中心自旋预测。两个中心的预测配对正好为 $G(L_R e_1)$。偶部的 $\ell$ 为零，故主项为上式负号。由[有号投影][odd]，除以 $\varepsilon_R^2$ 后的误差为 $O(l^{2\beta}(l/d)^\eta)$，其中 $\eta>0$。取 $\delta$ 足够小使之趋零。截尾误差用 (3) 支付。此证明保持 $R$ 在原格，不先把间距固定传给切线。导数用 Cauchy 公式即可。

设 $u_R(t),v_R(t)$ 是两个单窗的第一根，即
$$
        u_R(t)=a_R y_{Re^t}(f),\qquad
        v_R(t)=a_R y_{Re^t}(\psi)/q .
$$
两枚在固定小圆盘内都有一致有界的解析延拓，实轴零点处各自的 $z$ 导数一致严格负，根值在正紧区间。这由单根稿及整函数的局部一致紧性得到，固定较小圆盘时可对所有充分大 $R$ 统一。还有
$$
      H_R(0,u_R(0))\asymp 1,\qquad
      J_R(0,v_R(0))\asymp 1                                      \tag{5}
$$
并皆为正。为核对下界，可先在格上取同一窗在单根处对遥远站的正法向，用[单根稿 (10)][simple]，除以 $G(0,y)$ 再送 $|y|\to\infty$。确切地，$F_R$ 用该稿的 $X_R$ 单位时，$D F_R(f)[e_y]$ 与 $G(0,y) R^3/a_R^2$ 在该极限一致可比。由隐微分，这一导数等于 $E[\sigma_y\sin(u_R X_R(f))]/(a_R u_R\,[-\partial_z A_R(0,u_R)])$，这里 $u_R=u_R(0)$。遂得 (5)。高斯尾允许先截断再送极限，或按单根稿的 Schwartz 版本直接使用。

## 选取一处换序

$r$ 在充分大的实轴上有统一有界的一阶、二阶导数，因为 $r(s_R+t)=qv_R(t)/u_R(t)$，上段对实 $R$ 同样成立。若 $r$ 收敛而 $q$ 异于极限，则两个单根最终相隔固定正距。由 (4) 及两枚单窗各自的统一第二根间隙，在合窗首根周围有一个共同复圆盘，其中只有一枚单根并有共同的斜率下界。对 $t$ 也适用隐函数定理的一致版本，给出第一种结论。即使另一个窗的第一根碰到胜出窗的后续根也无影响。

若 $r$ 不收敛，对 $n$ 充分大的整数，集合 $E_n=\{s\in[n,n+1]: |r'(s)|\le n^{-2}\}$ 的像长至多 $n^{-2}$。可用一维面积公式，或先用一阶导数连续性在开邻域分段积分。像长可和，所以对几乎处处的 $q\in(r_-,r_+)$，全部充分晚的 $s$ 满足
$$
                r(s)=q\quad\Longrightarrow\quad |r'(s)|>s^{-2}.
$$
任一这样的 $q$ 有无穷多趋于无穷的实原像。每次取离 $e^s$ 最近的整数 $R$，有 $|s_R-s|=O(1/R)$。立刻得到
$$
      u_R(0)-v_R(0)=O(1/R)=o(\varepsilon_R),\qquad
      \ell_R:= u_R'(0)-v_R'(0),\qquad |\ell_R|\gtrsim s_R^{-2}.      \tag{6}
$$
这是保持 $q$ 固定及只用整数分母的关键。这里 $\ell_R$ 是实斜率差，与远端泛函 $\ell$ 无关。

## 两根所在的小圆盘

先说明 $q$ 任取时充分大整数 $R$ 的合窗第一根单纯性。用任意反例列取子列，两张单窗第一根各有极限。异于彼此时与前述第一种情形同证。极限相同时，沿子列取围住公共极限的固定小圆，两个单窗各恰有一个单根，$t$ 可在一个固定复邻域内变化。由 (4) 及 Rouché，$P_R$ 在圈内恰有两个根，按重数计。在实 $t=0$，
$$
            P_R(0,u_R(0))=-\varepsilon_R^2
                         [H_R(0,u_R(0))J_R(0,u_R(0))+o(1)]<0 .
$$
用到了两个根的距离趋零及 (5)。在小圆的两个实端点合窗配分为正，故两根均实且相异。第一根之前没有其它零点，由单窗极限与零到小圆的紧区间上的一致收敛即可。此论证只要求任意给定反例列有这样的子列。

现在沿 (6) 的列工作。令 $m_R=(u_R+v_R)/2$，换元
$$
              t=\frac{\varepsilon_R}{\ell_R}\tau,\qquad
              z=m_R(t)+\varepsilon_R \xi .
$$
在任意固定的复 $(\tau,\xi)$ 紧集上，$(u_R(t)-v_R(t))/\varepsilon_R=\tau+o(1)$，因为 (3)、(6) 给 $\varepsilon_R/\ell_R^2\to0$。记
$$
 \begin{aligned}
      h_R &= \partial_z A_R(0,u_R(0))\partial_z B_R(0,v_R(0)),\\
      c_R^2&=\frac{H_R(0,u_R(0))J_R(0,v_R(0))}{h_R}.
 \end{aligned}
$$
$h_R,c_R$ 取值于正紧区间。按 (4) 有下列趋近，允许对新变量作任意固定阶导数，
$$
    \boxed{\qquad
       \frac{P_R(t,m_R(t)+\varepsilon_R\xi)}
                   {\varepsilon_R^2 h_R}
              =\xi^2-\tau^2/4-c_R^2+o(1).
    \qquad}                                                        \tag{7}
$$
在固定小 $\tau$ 圆盘内，较小的根有解析分支 $\xi_-(\tau)=-\sqrt{c_R^2+\tau^2/4}+o(1)$，其余项的一二阶导数在零亦为小量。这由小圈积分或简单根隐函数定理得到。故 $\zeta_R(t)=m_R(t)+\varepsilon_R\xi_-(\ell_R t/\varepsilon_R)$，一阶导数在零一致有界，二阶满足
$$
                  C_R(f,q)=
            \frac{\ell_R^2}{4\varepsilon_R c_R\,m_R(0)}(1+o(1)).
                                                                    \tag{8}
$$
因 $\ell_R^2/\varepsilon_R\to\infty$，共同中心的有界二阶导数及对数中的一阶导数平方都已吸收。得 (2) 第一项。若第二根记为 $\zeta_{R,2}$，同一计算给
$$
      C_R(f,q)\log\frac{\zeta_{R,2}(0)}{\zeta_R(0)}
         =\frac12\left(\frac{r'(s_R)}{r(s_R)}\right)^2(1+o(1)).
                                                                    \tag{9}
$$

取足够大的固定 $\tau$ 圆盘含 $\pm2i c_R$ 且留有统一余量。在 $\xi$ 方向取更大固定圆，由 (7) 恰圈住两枚根。两根之和与平方和由对数导数的圆周积分求出，均关于 $\tau$ 全纯且与二次多项式的相应函数相差 $o(1)$。故判别式，即两根差的平方，为
$$
                          \tau^2+4c_R^2+o(1).
$$
两枚简单零点分别为 $\tau=\pm2 i c_R+o(1)$。这里可用固定小圆上的 Rouché，或沿 $c_R$ 的收敛子列证明。各处 $\xi=o(1)$，用 (7) 和导数一致性，$\partial_\tau$ 及 $\partial_{\xi\xi}$ 皆非零，回到原变量仍有 (2) 所述非零性。在变换后的 $\tau$ 盘内两支就是该二根组，简单判别式零点给平方根分支，故不能有从实轴较小根延拓、覆盖该零点的单值解析芽。由 (3)、(6) 及 $m_R'$ 的一致有界性得 (2) 后两项。

## 剩余估计与限制

证明中固定 $q$，沿跨过该常数的各列使用共用的 $f,\psi,B$。若只检查一枚随 $R$ 调整使两根对齐的 $q_R$，即使 C 成立也不能靠上述二择排除峰。反过来，若预设 $q$，为真的全极限也有一枚例外值 $r_*$。没有对例外值作任何有界性主张。若 C 失败，出现 (2) 的窗族含每个分离的 $f$ 对应的一整段几乎处处的系数。要得到 C，尚需证明这段固定系数上的原格峰或复重根不可能出现。

[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[far]: ../../20261211-tangent-uniqueness/transport/charge.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[two]: ../../20261211-ising-kac-fold/extremal/remote.md
[units]: ../../20261211-tangent-uniqueness/transport/mesh.md
