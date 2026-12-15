# 只读一枚球窗的两宽，得到全尾精确比较

[原格正和 (1)–(6)](curvature-sum.md) 的四次方分解还可直接作用于**原始高斯窗方差的尺度导数**。以下不取任何连续场，不接入旋转或正质量谱假设。用到[滑动红外界](https://arxiv.org/pdf/1912.07973#page=28)、镜面对称、轴向转移正性和格点和估计。

## 结论

令
$$
 p(x)=(4\pi)^{-3/2}e^{-|x|^2/4},\quad
 Q_R=E M_{1/R}(p)^2,\qquad A_R(f)=E|M_{1/R}(f)|.
$$
存在固定 $K>0$，在所有充分大的实数 $R$ 上
$$
 \boxed{\qquad
 -3<\partial_{\log R}\log Q_R
       \le -1+C/\chi_R,\qquad
 -3<\partial_{\log R}\log Q_R^+<-1,\quad Q_R^+=Q_R+K/R^3 .
 \qquad}                                                         \tag{1}
$$
这里 $\chi_R=\sum_{\|x\|_\infty\le R}G(x)$。修正项只相当于固定强度的白噪声方差，**无需实际加入噪声**。只读一倍和二倍窗，设
$$
 v_R=\frac{2Q_{2R}^+}{Q_R^+},\quad h_R=(1-v_R)(v_R-1/4)>0,
 \quad M_f=\sup_x(1+|x|)^5(|f(x)|+|x|\,|\nabla f(x)|).
$$
取与测试窗无关的充分小常数 $\alpha>0$，定义
$$
             \mathcal N_R(f)=M_f\sqrt{Q_R^+}+\alpha h_R A_R(f).      \tag{2}
$$
这是实 Schwartz 空间上的范数。记 $I(R,S)=\int_R^S h_u\,du/u$。则对所有 $S\ge R$、$R$ 充分大和所有 $f\ne0$ 同时有
$$
 \boxed{\qquad
 (R/S)^{3/2}\exp(c I(R,S))\le
 \frac{\mathcal N_S(f)}{\mathcal N_R(f)}
 \le (R/S)^{1/2}\exp(-c I(R,S)).
 \qquad}                                                         \tag{3}
$$
常数与起点不依赖于 $S/R$。没有渐近倍率误差，没有在区间上作历史极值。测 $\mathcal N_R$ 只需当下的一阶绝对矩及两宽方差。$h_R>0$，因此从 (2) 扣除第一项可以在每个充分大的有限半径逐窗恢复所有 $A_R(f)$。若只测同心正高斯混合，$M_f$ 可换成 $\sup_x(1+|x|)^5|f(x)|$，同时保留逐点序。

特别，直接对未修正的球窗有
$$
 \frac{R^3}{S^3}<\frac{Q_S}{Q_R}
 \le \frac RS\left(1+\frac{K}{R^3Q_R}\right)
 \le \frac RS\left(1+\frac C{\chi_R}\right)\qquad (S>R).           \tag{4}
$$
上盖也可保留 $-K/(S^3 Q_R)$ 一项。这比[低频逼近](curvature-wide.md)对球窗给出的 $o_R(1)$ 有确定的误差量级。

## 双 Laplace 和的原始高斯表示

令 $t=(8R^2)^{-1}$，$D=t\partial_t$，置
$$
 X(t)=\sum_x e^{-t|x|^2} G(x),\qquad Y(t)=tX(t),\qquad
 A(t)=\sum_x e^{-t|x|^2}\Delta_{\rm lat}^2G(x).
$$
由[正和稿 (1)–(6)](curvature-sum.md#四次方的分解和奇偶层)，存在固定 $C_0$ 使
$$
 B(t)=A(t)+C_0t^2/2,\quad B''(t)\ge1,\quad
 B(t)\asymp t^2 X(t),\qquad X(t)\asymp\chi_R                      \tag{5}
$$
于小 $t$ 成立。$B(0+)=0$。

对格差分作两次分部求和。连续公式为
$$
 \Delta^2 e^{-t|x|^2}
       =t^2(60-80t|x|^2+16t^2|x|^4)e^{-t|x|^2}.
$$
格二次 Laplace 与此之差的绝对值至多 $C t^3 e^{-t|x|^2/2}$，再取一次 $D$ 导数有同样上盖（可把指数常数缩小）。这是因为格模板与连续四阶算子在次数至多五的多项式上相同，六阶空间导数至多为 $C t^3$ 乘放宽的高斯。故
$$
 \frac{B(t)}{t}=16(D+1/2)(D+3/2)Y(t)+E_0(t),\qquad
 |E_0|+|D E_0|\le C t.                                             \tag{6}
$$
这里用到 $X(t/4)\le C/t$，来自滑动红外上盖。

## 正的逆核

$Y,B(t)/t$ 及其一阶 $D$ 导数在零端有界。对 $Y$ 用高斯求导，对 $B$ 用凸性及 (5)。$D+a$ 在零端有界函数上的逆为 $g\mapsto\int_0^1 u^{a-1}g(ut)du$，$a>0$。因此
$$
 Y(t)=\frac1{16}\int_0^1(u^{-1/2}-u^{1/2})\frac{B(ut)}{ut}\,du+O(t)
$$
且 $D$ 求导后误差仍为 $O(t)$。由 $D(B(t)/t)=t^{-1}\int_0^t s B''(s)ds$ 和正项换序，得到
$$
 \boxed{\quad
 DY(t)=E(t)+O(t),\qquad
 E(t)=\frac18\int_0^t \sqrt{s/t}\,(1-\sqrt{s/t})^2 B''(s)\,ds .
 \quad}                                                           \tag{7}
$$
直接有
$$
 E(t)\ge c t,\qquad E(t')\le2 E(t)\quad(t/4\le t'\le t).            \tag{8}
$$
第二式因为 $0\le s\le t'$ 时平方因子较小、首个平方根至多放大二倍。由此即使 $E(t)/Y(t)$ 非常小，也能按**当前**的值控制未来二倍宽度中的同一种量。

另记 $Z(t)=-D X(t)=t\sum|x|^2 e^{-t|x|^2}G(x)$。同样有
$$
 Z(t)\ge c t X(t),\qquad Z(t')\le C Z(t)\quad(t/4\le t'\le t).     \tag{9}
$$
首式用 $X(t)-1\gtrsim X(t)$。第二式中半径 $t^{-1/2}$ 内逐点可比。外部用[坐标单调与斜面比较](curvature-mirror.md#镜面比较)，$G(x)\le G(\lfloor c/\sqrt t\rfloor e_1)$，故对 $Z(t')$ 的外部贡献至多 $C t^{-3/2}G(\lfloor c/\sqrt t\rfloor e_1)$。取 $c$ 充分小，$Z(t)$ 在一范数介于 $c/(4\sqrt t)$ 和 $c/(2\sqrt t)$ 之间的环上即支付这一量。

## 回到格心采样

格上两次高斯相乘补平方，离散中心至多有半格偏移。Poisson 求和给
$$
 RQ_R=c_*Y(t)+E_1(t),\qquad
 c_*=8(8\pi)^{-3/2},\qquad
 |E_1|+|D E_1|\le C e^{-c/t}.
$$
各偏移的非主项有同一指数上盖，乘多项式及其固定导数仍保留。故 $D(R Q_R)\ge-Ct$，$D(R^3Q_R)$ 则为 $-c_* Z(t)/8$ 加指数小误差。因 $D=-\tfrac12\partial_{\log R}$，得到 (1) 首式。取固定大 $K$，则 $R Q_R^+=RQ_R+8K t$，有
$$
 D(RQ_R^+)\asymp E(t),\qquad -D(R^3Q_R^+)\asymp Z(t).
$$
前者由 (7)、(8)，后者由 (9)。定义两个严格正的余量
$$
 u(R)=-\partial_{\log R}\log(RQ_R^+),\qquad
 l(R)= \partial_{\log R}\log(R^3 Q_R^+).
$$
它们相加为二，得 (1) 后式。由 (8)–(9) 及 $X(t')\asymp X(t)$，有
$$
 u(S)\le C u(R),\qquad l(S)\le C l(R)\qquad (R\le S\le 2R).         \tag{10}
$$
注意 (10) 并未把操作过程中的 $O(t)$ 丢入可能趋零的主量，而是先加入了固定正修正。

## 共享两端余量

用 $\dot v=\partial_{\log R}v$。因 $v_R=\exp(-\int_R^{2R}u(s)ds/s)$ 且 $4v_R=\exp(\int_R^{2R}l(s)ds/s)$，(10) 给
$$
 1-v_R\le C u(R),\qquad
 v_R-1/4\le C l(R),\qquad
 |\dot v_R|\le C\min(u(R),l(R)).
$$
从而 $h_R+|\dot h_R|\le C\min(u(R),l(R))$。由于 $A_R(f)/(M_f\sqrt{Q_R^+})$ 及其对数半径导数均一致有界，见[铺盒估计](absolute.md#格点输入与紧性)，
$$
 \left|\partial_{\log R}\log\frac{\mathcal N_R(f)}{M_f\sqrt{Q_R^+}}\right|
          \le C\alpha\min(u(R),l(R)) .
$$
对数局部 Lipschitz，导数界取几乎处处。固定小 $\alpha$ 后两端各保留一半以上余量，积分即得 (3)。高斯混合的保序版本用 $|x\cdot\nabla f(x)|\le C f(x/2)$。式 (4) 直接在修正前后各取 (1) 的一侧积分。
