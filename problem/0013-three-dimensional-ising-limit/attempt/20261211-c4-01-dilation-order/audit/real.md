# 穿孔平面的正根乘积与实倾斜比较

ising-c4-01 · Lacia。独立核对[有号角锥](../rank/cone.md)的实轴推论。以下直接在实际切线上做穿孔平面分解，不经过有限格对数的增长极限。沿用[阵列核验](transfer.md)中关于有号相位、严格远端和指数矩的上游假设。只需把 [t13s 严格次二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md) 用在两枚固定的非负光滑紧支窗上。先给一条场的等式，继而给两场序及可变阈值版本。

## 单场恒等式

固定实际场 $Z$ 的任一正常数倍。令 $u,v$ 为实非负光滑紧支窗，至少一个非零。取
$$
 \begin{aligned}
    F(z)&=z u-v/z,\qquad
    R_s=\sqrt s\,u+v/\sqrt s,\qquad r_s=\sqrt s\,u-v/\sqrt s,\\
    K_Z(R)&=\log E e^{Z(R)},\qquad Q_Z(R)=-iJ_Z(iR),\\
    U(w)&=M_Z(F(\sqrt w)),\qquad
    k(x)=k_Z(F(\sqrt x))\quad (x>0).
 \end{aligned}
$$
$k$ 在根上的取值不影响任何积分。由整体翻号，$U$ 在 $\mathbb C\setminus\{0\}$ 单值全纯。$w$ 不在非负实轴时，可选 $\sqrt w$ 在上半平面，$z$ 和 $-1/z$ 都在上半平面，所以 $U$ 此时无零，且 $U(-s)=e^{K_Z(R_s)}>0$。对任意 $s>0$，
$$
   \boxed{\quad
    \frac{D K_Z(R_s)[r_s]}{2s}
       =\frac{d}{ds}\log U(-s)
       =\int_0^\infty \frac{k(x)}{(x+s)^2}\,dx .
   \quad}                                                           \tag{1}
$$
计数是沿 $F(\sqrt x)$ 从负方向到正方向的有号计数。若 $u=v$，则 $x=1$ 处输入为零，此时计数为零。

## 穿孔平面分解

Cauchy–Schwarz 和单窗增长界给
$$
           \log |U(w)|\le C_{u,v}(1+|w|^{2/3}+|w|^{-2/3}).
$$
因此外部正根数、内部倒根数均为 $O(R^{2/3})$。详细地，取圆上无零的固定半径 $r_0$，写 $L(r)$ 为 $\log|U|$ 的圆均值。对 $r\ge r_0$，
$$
     L(r)=L(r_0)+j_0\log(r/r_0)
           +\sum_{r_0<\xi<r}\log(r/\xi),
$$
$j_0$ 为 $U$ 在起始圆的绕数，$\xi$ 遍取按重数的正根。此式由避根半径上对 $\log r$ 微分得绕数、越过根时绕数增加相应重数得到。取 $r=2R$ 给外部计数，改用 $U(1/w)$ 给内部计数。特别地
$$
      \sum_{\xi\ge1}\xi^{-1}+\sum_{\xi<1}\xi<\infty.
$$
故下列两个乘积都在相应紧集一致收敛，
$$
         P(w)=\prod_{\xi\ge1}(1-w/\xi)
                     \prod_{\xi<1}(1-\xi/w).
$$
对适当整数 $j$，$U(w)/[(-w)^j P(w)]$ 无零且绕数为零，所以有单值全纯对数 $A(w)$。为排除对数的非恒定 Laurent 项，可按上述计数分二幂壳求和，得 $\log^+|P(w)|\le C(1+|w|^{2/3}+|w|^{-2/3})$。$P$ 的圆均对数非负，因为每因子均值为 $\log^+$ 的相应半径比。故 $\log^-|P|$ 的圆均值也受同一上盖。于是 $(\Re A)^+$ 的圆均值满足同一增长界。$\Re A$ 的圆均值为常数，所以其绝对值也有同阶圆均上盖。若 $A(w)=\sum_{j'\in\mathbb Z} A_{j'} w^{j'}$，$\Re A$ 的第 $n\ge1$ 个圆 Fourier 系数为
$$
          \tfrac12(A_n r^n+\overline{A_{-n}}r^{-n}).
$$
分别送 $r\to\infty$ 和 $r\downarrow0$，因增长阶严格小于一，得到二者均为零。由负轴正性最终有
$$
                U(w)=C(-w)^j P(w),\qquad C>0 .                       \tag{2}
$$

在开上半平面取从负轴实值规定的对数。由[阵列稿 (6)](../rank/transfer.md#上半平面给出的计数)，令 $w\to x+i0$ 时边值虚部为 $-\pi k(x)$。这里沿路径使用的两个参数是 $z=\sqrt w$ 和 $-1/z$，都在开上半平面，负轴时都在正虚轴。对 (2) 逐因子取边值，
$$
         k(x)=j+\sum_{\xi\ge1}\mathbf1_{\{x>\xi\}}
                  -\sum_{\xi<1}\mathbf1_{\{x<\xi\}}.
$$
特别地 $|k(x)|=O(1+x^{2/3}+x^{-2/3})$，带核绝对可积。三项逐个积分得到 $j/s$、$1/(s+\xi)$ 及 $-\xi/[s(s+\xi)]$，恰好是 (2) 在 $w=-s$ 对 $s$ 求对数导数的各项，故 (1) 成立。该论证处理了可能含无穷多负向根的内端，也确定了零处的幂次。

## 连续相位及附加阈值

在上半平面令 $z=\sqrt w$ 取第一象限分支。则 $J_Z(F(z))$ 的虚部严格正，在负轴的 $w=-s$ 处为 $iQ_Z(R_s)$，且 $Q_Z(R_s)>0$。对任意 $d>0$，$\log(1-i d J_Z(F(z)))$ 的虚部有界，负轴虚部为零，正轴边值为 $-\arctan(d J_Z(F(\sqrt x)))$。有界调和函数的 Poisson 公式以及 Cauchy–Riemann 方程给
$$
  \frac{d}{ds}\log(1+d Q_Z(R_s))=
          \frac1\pi\int_0^\infty
              \frac{\arctan(d J_Z(F(\sqrt x)))}{(x+s)^2}\,dx .
$$
具体地，对任意上半平面全纯 $L$，若 $\Im L$ 有界且负轴为零，$L$ 在负轴实解析，则 $(d/ds)L(-s)$ 等于其虚部边值乘 $-1/[\pi(x+s)^2]$ 的积分。在负轴取向内法导即得此式。合并 (1) 即
$$
    \frac{d}{ds}\,[K_Z(R_s)+\log(1+d Q_Z(R_s))]
          =\int_0^\infty \frac{\theta_{Z,d}(F(\sqrt x))}
                                      {\pi(x+s)^2}\,dx.             \tag{3}
$$

还可用任意 $a,b\ge0$ 构造 $g(z)=a z-b/z$。$J_Z(F(z))+g(z)$ 在开上半平面仍有严格正虚部。因而
$$
        L(w)=\log(J_Z(F(z))+g(z))-\log z
$$
的虚部有界，两项取上半平面主支。负轴上 $L(-s)$ 为 $\log((Q_Z(R_s)+a\sqrt s+b/\sqrt s)/\sqrt s)$。正轴虚部为 $\pi\mathbf1_{\{J_Z(F(\sqrt x))+g(\sqrt x)<0\}}$，略去离散的原极点及新零点。新函数不可能恒零，因在开上半平面虚部严格正。由同一 Poisson 导数公式，
$$
 \begin{aligned}
   &\frac{d}{ds}\left[
       K_Z(R_s)+\log\frac{Q_Z(R_s)+a\sqrt s+b/\sqrt s}{\sqrt s}
                    \right]\\
   &\hspace{12mm}=
      \int_0^\infty
        \frac{k(x)-\mathbf1_{\{J_Z(F(\sqrt x))+g(\sqrt x)<0\}}}
                                  {(x+s)^2}\,dx .
 \end{aligned}                                                       \tag{4}
$$
以上不需要对数在实极点自身有界。

## 两场比较

对[角锥稿](../rank/cone.md)的不可单独减小坐标的可行对 $(p,q)$，把共同短距极限 $Y_0$ 乘 $q$ 记为 $Y$，令 $X=X_0$、$P=pq$。将原负窗改写为 $qv$，则对所有正窗对有
$$
  k_X(u-Pv)\le k_Y(u-v).
$$
相同计数时 $J_X(u-Pv)\le\lambda J_Y(u-v)$ 对每个 $1\le\lambda\le P$ 成立，因为 $J_{q Y_0}(w)=q^{-1}J_{Y_0}(qw)$。于是 (1) 右侧有序，(3) 右侧在 $d_X=d,d_Y=\lambda d$ 时也有序。对 (4)，$X$ 取辅助阈值 $\lambda g$，$Y$ 取 $g$。原计数不同时差至少为一，足以支付任一指标。原计数相同时，$J_Y+g<0$ 必有 $J_X+\lambda g<0$，故右侧仍有序。

记 $R=u+v,r=u-v,S=u+Pv,\sigma=u-Pv$。取 $s=1$，三式依次给
$$
       D K_X(S)[\sigma]\le D K_Y(R)[r],                              \tag{5}
$$
$$
 \begin{aligned}
    D K_X(S)[\sigma]+\frac{d\,D Q_X(S)[\sigma]}{1+d Q_X(S)}
      &\le
    D K_Y(R)[r]+\frac{\lambda d\,D Q_Y(R)[r]}{1+\lambda d Q_Y(R)},  \tag{6}\\
    D K_X(S)[\sigma]+
       \frac{D Q_X(S)[\sigma]+\lambda(a-b)}{Q_X(S)+\lambda(a+b)}
      &\le
    D K_Y(R)[r]+
       \frac{D Q_Y(R)[r]+a-b}{Q_Y(R)+a+b}.                           \tag{7}
 \end{aligned}
$$
在 (7) 对 $a+b$ 固定时，差关于 $a-b$ 仿射，故只需取 $a=0$ 或 $b=0$。取 $u=t h,v=0,a=t c,b=0$，$t\downarrow0$ 后提取二次项，得到
$$
       \frac{V_Y(h)-V_X(h)}2\ge
           \frac{P_Y(h)}{I+c}-\frac{P_X(h)}{I+\lambda c}.
$$
这复现[交错根稿 (6)](transfer.md#方差缺口与全阶矩)，但此处取的是角锥的场单位和 $P$。只用正输入相位序时可直接取 $v=0$，换成全排名的相应单位和常数。

最后，各对右侧之差都是同一个正测度对 $(x+s)^{-2}$ 的积分。因此相应左侧的**对数导数差**对 $s$ 完全单调，任何固定次数微分都合法。参数 $a,b,d,\lambda$ 在微分时固定。若用角锥严格性且 $P>1$，仅计数的 (5) 在非平凡输入时严格，因为一枚根的严格分离已经在正测度区间上提供正余量。未得到对所有 $u,v$ 的统一乘法常数。

## 任意奇 Pick 辅助项

这里的奇 Pick 函数指在上半平面全纯、虚部非负且 $g(-\bar z)=-\overline{g(z)}$，允许零函数。无需其整个实边界都取实值。由 Herglotz 表示的对称性，
$$
     g(z)=z B(z^2),\qquad
     B(w)=c+\int_{[0,\infty)}\frac{d\nu(t)}{t-w},
     \quad c\ge0,\quad \int\frac{d\nu(t)}{1+t}<\infty.               \tag{8}
$$
确实上半平面的表示测度偶，对正负点合并再取平方推前，零点原子给 $-b/z$。反向每个被积核都是奇 Pick 函数。以紧区间上的有限正原子逼近测度，$B$ 在切平面 $\mathbb C\setminus[0,\infty)$ 的紧集上一致逼近，任意预定有限阶导数亦然。

令 $z=\sqrt w$ 取上半平面支，$F_X(z)=zu-Pv/z,F_Y(z)=zu-v/z$，写 $J_Z^*(z)=J_Z(F_Z(z))$、$U_Z(w)=M_Z(F_Z(z))$。对每个 $1\le\lambda\le P$，
$$
 \boxed{\quad
      H_g(w)=
       \log U_X(w)-\log U_Y(w)
        +\log(J_X^*(z)+\lambda g(z))
        -\log(J_Y^*(z)+g(z))
      \quad}                                                        \tag{9}
$$
是 $w$ 的 Pick 函数，负轴上实值。前两项用负轴实对数提升，后两项各用上半平面主支。若两场改用其它正磁单位，应先依上节归一才应用本式。

先看 $\nu$ 为有限原子和。此时 $g$ 在正轴为实，除有限枚极点。前节辅助阈值的计数证明逐字适用，略去额外的离散极点即可。由 (2) 的乘积，每个 $\log U_Z$ 的虚部是边值 $-\pi k_Z$ 的 Poisson 积分。可对每因子先做，因 $|k_Z(x)|\lesssim 1+x^{2/3}+x^{-2/3}$，分开两端后可以求和。后两对数的虚部有界，故 $\Im H_g$ 是非负边值的 Poisson 积分。在上半平面及负轴附近取有限原子逼近，所有对数的分支由取值规定，得一般 $g$ 的结论。特别地，$H_g$ 有支撑于非负轴的 Herglotz 测度，没有线性项。末句也可由前两项的上述增长和后两项的虚部有界直接得到。其在 $(-\infty,0)$ 上的每一阶正阶导数非负。

### 轴上一次与二次导数

取 $s>0$，固定 $B(-s)=b_0$，则
$$
           0\le B'(-s)=b_1\le b_0/s.
$$
每个可取值都由 $B(w)=a-b/w$ 实现，只须 $b=s^2 b_1$、$a=b_0-s b_1$。因此轴上固定点的值与一次导数没有新参数，恰由 (7) 检验。再固定 $b_1$，若 $b_0>0$，
$$
       \frac{2b_1^2}{b_0}\ \le\ B''(-s)\ \le\ \frac{2b_1}{s}.          \tag{10}
$$
取总量 $b_0$ 的权，有限 $t$ 部分为 $d\nu(t)/(t+s)$，另将 $c$ 置于无穷点。$b_1,B''/2$ 就是 $1/(t+s)$ 的一次、二次矩，两端由 Jensen 和支撑界得到。上端由 $a-b/w$ 给出，若 $b_1>0$ 下端可由仅一枚原子 $t=b_0/b_1-s$ 给出，$b_1=0$ 则取常数。中间值由混合两种测度实现。故在 $H_g''(-s)\ge0$ 中固定 $b_0,b_1$ 后，关于 $B''$ 的仿射条件应检验这两个端点，内点极点一般不能仅从匹配一阶数据的 $a-b/w$ 读取。

### 离轴角域与导数可取集

取 $\arg z=\theta\in(0,\pi/2)$。在这个固定点，$g(z)$ 的全部可取值恰为
$$
         \{a z-b/z:a,b\ge0\}
          =\{r e^{i\phi}:r\ge0,\ \theta\le\phi\le\pi-\theta\}.
$$
每个核 $z/(t-z^2)$ 在该扇形，两个边界方向均可用，故只测离轴的值仍不需额外极点。$J_X^*,J_Y^*$ 本身也都是奇 Pick 函数，因而各自属于该角域。由 (9)，
$$
   \Im(\log U_X-\log U_Y)
       \ge \sup_{\lambda,g}
             [\arg(J_Y^*+g)-\arg(J_X^*/\lambda+g)] .                 \tag{11}
$$
固定 $\lambda$ 时，右边括号作为扇形变量 $g$ 的函数是有界调和函数，在无穷处趋零，故只须检验两条边界射线及零。沿 $g=a z$，$\arg(J_X^*+\lambda g)$ 随 $\lambda$ 非增，所以取 $\lambda=P$ 最强。沿 $g=-b/z$ 则取 $\lambda=1$ 最强。还可对每条射线 $g=r e^{i\phi}$ 直接微分。写 $A=e^{-i\phi}J_Y^*$，$B_*=e^{-i\phi}J_X^*/\lambda$，内部驻点满足
$$
     (\Im B_*)|A+r|^2=(\Im A)|B_*+r|^2 .
$$
这至多是二次方程，恒等时只需端点。

若同时检验离轴导数，额外极点带来新的取值。写 $w=x+i y$，$y>0$，已固定 $B(w)$ 且 $U=\Im B(w)/y>0$。由 (8) 置
$$
        d\pi(t)=\frac{d\nu(t)}{U |t-w|^2},\qquad
        T=x+\frac{\Re B(w)}{U}.
$$
$\pi$ 为非负轴上的概率，且
$$
    \boxed{\qquad
      E_\pi t\le T,\qquad
      \frac{B'(w)}{U}= E_\pi\frac{t-\bar w}{t-w}.
    \qquad}                                                         \tag{12}
$$
反过来，每个这样的概率都给同一 $B(w)$ 及右侧导数。取 $d\nu=U|t-w|^2d\pi$，$c=U(T-E_\pi t)$ 即可，有限一阶矩支付 (8) 的可积性。若 $\Im B(w)=0$，则 $B$ 是非负常数，导数为零。对于 $T>0$，$a-b/w$ 只给 $\pi=\delta_0$，而任意 $0<t\le T$ 的 $\delta_t$ 都给不同导数。

例如 $\arg w\in(\pi/2,\pi)$ 时，(9) 的 Herglotz 表示给
$$
      H_g'(w)\in
        \{r e^{i\phi}: r\ge0,\ 0\le\phi\le2(\pi-\arg w)\},
             \qquad |H_g'(w)|\le\frac{\Im H_g(w)}{\Im w}.           \tag{13}
$$
首式因 $(t-w)^{-2}$ 都在此凸角域，次式取积分绝对值。固定 $B(w)$ 时，$g'(z)=B(w)+2wB'(w)$，所以 $H_g'(w)$ 关于 $B'(w)$ 仿射。检验任意实线性上盖只需 (12) 中的一枚或两枚原子。确实先将概率用有限原子逼近，向下取整和截断可使均值不增，(12) 的连续有界被积函数保证收敛。在每个有限支持上用线性规划，保持总量和一条均值上盖的极点至多含两枚原子。对模的上盖也可逐个角度的实部作同样检验。以上只声称可取导数的范围扩大，尚未证明它在原模型上一定产生额外严格不等式。
