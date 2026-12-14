# 真实的每个偶数分组都有热交换奇性

## 1　结论与思路

取题定三维临界 Ising 模型的任一实际切线 $X$。在[单通道反演](criticalvertex.md)、[热交换](pwavethermal.md)、[热顶角递推](signflowward.md)、[磁对短弦 (6)](bisector.md)的无条件部分及其上游候选前提下，另用[矩阵不等式 (3)](matrixghs.md)、[真球面低谱第 2 节](spincircle.md)的球面乘法遍历输入、[全轨道第 2–3 节](whole.md)的相容读数论证和[单镜预测][mirror]。本稿是纸面候选。不用面积等号、周期性、共形性或低谱重数假设。

**结论。** 对任意偶数 $m\ge2$，远热勒让德系数 $B_m$ 在每个非空非例外开片都不恒为零。于是每个 $i,j\ge2$ 的偶数对分，在一般硬构型上都能由[单通道反演 (2)](criticalvertex.md)的一次软径向导数看出真空不可约磁顶角的真实热奇性。特别从四腿到六腿的二四分组以及八腿的四四分组，不再有二腿常数形状的例外。

证明先沿用[固定端卷积](signflow.md)中的对数机制，改用一枚在远处放宽的窗。在漏阶假设下，同一个线性泛函在热磁积上对数发散，在三枚磁点的非例外测试上却保持有界。沿遍历典型切线，真球面只需保留一个有限维子空间就能记录这两件事。由此构造一份翻号奇、平移不变的真实远荷。它的三磁函数只能支在有单腿零动量的地方，同时任何一枚磁点远移都有非零的二腿极限。这两个结论因二腿形状在远端增长而矛盾。

## 2　漏阶时的全尺度单位

$B_2$ 非消失已知。若有更高漏阶，由[热顶角递推 (1)](signflowward.md)逆否和实解析性得 $B_4\equiv0$。这是在所有非例外构型上的等式。此条件在实际切线紧集上封闭并随伸缩保持，由[镜奇稿第 5 节](signflowodd.md)所用的二荷及有限树连续性、换单位即可。若非空，在其上取任意固定充分大整数倍率 $b$ 的伸缩变换 $S$ 的遍历不变概率。以下只需该概率的一枚双向典型切线 $X$，无需起始那一枚自身回归。

定 $G(r)=E[X(0)X(rn)]$，$K(r)=E[\epsilon(0)\epsilon(rn)]$，$G(1)=K(1)=1$，$g=\sqrt G,\ k=\sqrt K$，$n$ 为单位向量。热标取正号，[远热荷][heat]定为 $\Lambda(\epsilon)=1$，[磁荷][mag]定为 $\mathcal L(X)=1$。写 $W=\widehat G$，
$a(r)=\Lambda(X(0)X(rn))$。由[热交换 (1)–(4)](pwavethermal.md)，$B_2=-c$，$c>0$，且
$$
 \begin{gathered}
 \widehat a(p)=-c W(p)^2\quad(p\ne0),\qquad
 a(r)\asymp r^3 G(r)^2,\qquad k(r)\asymp [r^3 G(r)]^{-1},\\
  (s/t)^\beta\lesssim g(t)/g(s)\lesssim(s/t)^\alpha,\quad
                 0<s\le t,\qquad 1/2<\alpha\le\beta<3/4 .
 \end{gathered}                                                     \tag{1}
$$
所以 $k$ 的滑动衰减指数可取 $h_-=3-2\beta$ 和 $h_+=3-2\alpha$，$a$ 的滑动增长指数可取 $\delta_-=3-4\beta$ 和 $\delta_+=3-4\alpha$，后二者都在 $(0,1)$。按[四腿式 (2)](signflow.md)，在非例外四腿有
$$
                 A_4=-c\sum_{i=1}^4 W(p_i)F_4 .                    \tag{2}
$$
$A_4$ 为四磁热荷，$F_4$ 为真空连通核。此处可换普通四点，因为删去的项不碰非例外支撑。

定义分离点核
$$
 H(y,z)=E[\epsilon(0)X(y)X(z)],\qquad
 L(y,z)=\Lambda(\epsilon(0)X(y)X(z)).
$$
在 $p,q,p+q$ 均非零处有
$$
                \widehat L(p,q)=-c(W(p)+W(q))\widehat H(p,q).      \tag{3}
$$
给出对[固定端第 2 节](signflow.md)的必要变动。用相同的硬腿 $K'/s-(p+q)/2,-K'/s-(p+q)/2$ 和任一非零非负光滑径向紧环带测试 $\phi(K')$。逆变换为 $\check\phi$。短弦减真空后用[磁对 (6)](bisector.md)提取 $\epsilon$，两侧公共主系数为
$$
   \int\check\phi(u)a(s|u|)\,du
     =-c\,s^{-3}\int\phi(K') W(K'/s)^2\,\frac{d^3K'}{(2\pi)^3}
                  \asymp -a(s)
$$
（末项指负号及模的双侧界）。用了 $W(K'/s)\asymp s^3G(s)$，其在缩放变量下任意固定阶导数有同阶上盖，由[二点谱证明](criticalchannel.md)。硬腿乘子遂消失。接触估计同所引第 2 节，具体把弦长 $r=s|u|$ 的分母改为 $a(r)$，再乘 $a(r)/a(s)$，此比至多给 $|u|^{\delta_-}+|u|^{\delta_+}$ 乘常数。$l=\min(1,|y|,|z|)>C r$ 时弦的外预测除以 $a(r)$ 至多 $C l^{-h_+}$，另两点按各自最近距付 $\beta$ 次幂。$h_++\beta<3$，$h_++2\beta<6$，$2\beta<3$ 保证局部可积。$l\le C r$ 时一枚或两枚磁点落近区的积分除以 $a(r)$ 后至多分别付 $C r^{3-3\beta-\delta_+}$、$C r^{6-4\beta-\delta_+}$。这里第一幂若独立取两个最差端点可能不正，实际在同一尺度用 (1) 给
$$
     r^3 g(r)^3/a(r)\lesssim 1/g(r),\qquad
     r^6 g(r)^4/a(r)\lesssim r^3 ,
$$
均趋零。近区按 $r$ 换单位后最近距碰撞至多付 $\beta$ 次幂一条边，内区两固定弦端距一，积分一致。远热荷仅多共同盒径多项式。故与 Schwartz 测试可逐盒求和，得到 (3)，$H,L$ 取局部可积延拓。以下也用到将全组位置除以 $R$，磁点除以 $g(R)$，热标除以 $k(R)$，远热荷乘 $k(R)$ 后的上述局部可积上盖。它们一致，因为换单位仍是实际切线，短弦、滑动幂与远荷的上盖一致。

## 3　热磁积的远磁荷有正下盖

记 $\ell(r)=\mathcal L(\epsilon(0)X(rn))$。由[有号磁首项][signed]和[单通道第 2 节](criticalchannel.md)的两团证明，对 $|z|>8|y|$ 和某个 $\gamma>0$，
$$
 H(y,z)=G(z)\left[\ell(|y|)+O\left(k(|y|)(|y|/|z|)^\gamma\right)\right],
                    \qquad |\ell(r)|\lesssim k(r).                 \tag{4}
$$
把 $y$ 缩回单位，用两枚互离小球的有界代表测磁首项即可，外点另留固定比例缓冲。以下给出相反方向的严格下盖，无需三点幂律公式。

在 $y,z\ne0$ 令
$$
                  D(y,z)=\frac{H(y,z)}{G(y)G(z)},\qquad D(y,y)=0 .
$$
短弦 (6) 给 $H(y,y+v)=a(|v|)(K(|y|)+o(1))$，故上述是连续延拓。对支撑离原点有正距离的实窗 $f$，设 $\int fG=0$。由[有号方差 (3)](matrixghs.md)的有限格不等式，对 $0,w$ 先用互离非负点窗再收窗，
$$
 \operatorname{Cov}(X(f)^2,X(0)X(w))
           \le2E[X(f)X(0)]E[X(f)X(w)]=0 .
$$
取 $w$ 足够小，磁窗重叠处用 Wick 上盖。除以 $a(|w|)$，令 $w\to0$，按外预测的二次收敛，得 $\int f(y)H(y,z)f(z)\,dy\,dz\le0$。各点取窄窗分别除以与 $G$ 的配对，故 $D$ 在系数和为零的方向半负定。对任意基点 $u$，矩阵 $D(y,u)+D(z,u)-D(y,z)$ 半正定，故
$$
                      \sqrt{D(y,z)}\le\sqrt{D(y,u)}+\sqrt{D(z,u)}.
$$
将 $u$ 送到无穷，(4) 给 $D(y,u)\to\ell(|y|)/G(y)$。取 $y,z$ 同半径 $r$ 且距离为 $\lambda r$，$\lambda$ 小而固定。换成 $r$ 单位后短弦下盖给 $H(y,z)\gtrsim G(r) k(r)$，因为中点距零可比一，单位热二点有统一正下盖，余项随 $\lambda$ 严格省幂。于是
$$
           \ell(r)\asymp k(r),\qquad
   J_R:=\int_{1<|u|<R}G(u)\ell(|u|)\,du\asymp\log R\quad(R\ge2).      \tag{5}
$$

## 4　同一份线性读数的三个极限

固定实径向 Schwartz 窗 $\varphi$，其 Fourier 变换非负非零且支于不碰零的紧环带。令
$$
 \varphi_R(w)=\varphi(w/R),\qquad \psi_R=G*\varphi_R,\qquad
 M_R=\psi_R(0)\asymp R^3 G(R).
$$
$\psi_R(R\,\cdot)/M_R$ 在 Schwartz 空间一致有界，由 (1) 及环带乘子导数界。对局部翻号奇的读数 $V$，取
$$
 \Omega_R(V)=\frac1{M_R}\int
          \big[\varphi_R(w)\Lambda(V X(w))
                  +c\psi_R(w) E[V X(w)]\big]\,dw .
$$
对二次可积的 $V$，先在有限盒将 $X$ 用窗积分，远热荷用局部一次范数界，再逐盒求和。对点积用上面的局部可积延拓。只需 $R\ge2$。以下是用到的全部值，
$$
 \begin{aligned}
 \Omega_R(X(0))&=0,\\
 \Omega_R(\epsilon(0)X(y))&=-c J_R+O_y(1)\quad(y\ne0),\\
 \Omega_R(V_\Xi)&=O_\Xi(1),\quad
     V_\Xi=\int\Xi(y_1,y_2,y_3)\prod_{i=1}^3 X(y_i)\,d^9y .
 \end{aligned}                                                      \tag{6}
$$
末行只对 $\widehat\Xi$ 光滑紧支且各 $p_i,p_i+p_j$ 都离零的测试断言。第一行由 (1) 的非零频式直接得到。末行用 (2)，因为 $w$ 腿频率在 $1/R$ 量级，总动量为零时全表非例外。$w$ 腿乘子正好抵消 $\psi_R$ 项，另外三项给
$$
 \Omega_R(V_\Xi)=-\frac c{M_R}\sum_{i=1}^3
       \int\Xi^{(i)}(y)\varphi_R(w)
                E[X(y_1)X(y_2)X(y_3)X(w)]\,d^9y\,dw,\qquad
                   \widehat{\Xi^{(i)}}=W(p_i)\widehat\Xi .
$$
每个积分至多 $C M_R$，由 Wick 和 $\int G(y-w)|\varphi_R(w)|\,dw\lesssim M_R$ 一致于 $y$。后式将 $|y-w|<R$ 用滑动幂积分，其余直接用 $G(R)$。

**中行的对数。** 写 $U_R(y)=\Omega_R(\epsilon(0)X(y))$，
$H_R(u)=M_R^{-1}\int H(u,z)\varphi_R(z)\,dz$。取径向光滑 $\chi$，在含 $\operatorname{supp}\widehat\varphi$ 的大球上为零，在两倍球外为一。以 $\chi(Rp)$ 为乘子记作 $P_R$。由 (3) 在其支撑上的等式，
$$
           U_R=(1-P_R)U_R-c (P_R G)*H_R .                           \tag{7}
$$
为免混淆，$1-P_R$ 是低频光滑截断。$U_R(Ry)$ 在每个单位盒的绝对积分有统一多项式上盖。确实第 2 节末的单位变换给 $L(Ry,Rz)$ 费用 $G(R)$，$H(Ry,Rz)$ 费用 $k(R)G(R)$，分别乘 $R^3/M_R$ 及 $R^3$ 都有界。故 $(1-P_R)U_R$ 在 $|y|\le R$ 一致有界。

在 $|u|=t<R/8$ 有
$$
 H_R(u)=\ell(t)+O\big(k(t)(t/R)^\eta\big)                             \tag{8}
$$
对某个 $\eta>0$。$|z|\le8t$ 的积分在除 $M_R$ 前由 $t^3 k(t)G(t)\lesssim1$ 控制，补入的首项同样。外侧用 (4)，缩小 $\gamma<3-2\beta$ 并在 $R$ 单位积分即可。另有 $H_R(R\,\cdot)/k(R)$ 在每个单位盒一致的多项式积分界，由与 $U_R$ 相同的换元。

在 $|v|\le2R$ 有 $P_R G(v)=G(v)+O(G(R))$，因为低频截断核为 $R$ 单位的 Schwartz 窗。在 $|v|>R$ 有 $|P_R G(v)|\le C_m G(R)(|v|/R)^{-m}$，任取 $m>3$。证明可对 $\chi(p)W(p/R)/(R^3G(R))$ 分二幂环，半径 $l\ge1$ 的环带在自身单位各阶导数至多 $C_j l^{-3+2\beta}$，逆变换逐环分部积分。故卷积确实存在，Fourier 式可按 Schwartz 测试解释。对固定 $y\ne0$，$|u|\ge R/8$ 的卷积总账由上面的积分界和 $R^3 G(R)k(R)\lesssim1$ 为 $O(1)$。$|u|\le 2(1+|y|)$ 用 (8)，两个可积奇点分离，费用 $O_y(1)$。中间各壳上将 $(P_R G)(y-u)H_R(u)$ 换成 $G(u)\ell(|u|)$，半径 $t$ 的二幂片误差至多
$$
               C_y\left(t^{-1}+(t/R)^{2\alpha}+(t/R)^\eta\right).
$$
这里用 $|\nabla G(u)|\lesssim G(u)/|u|$ 和 (1)。可求和，(7) 遂给 (6) 中行。此步没有给例外动量上的项预设延拓。

## 5　用真球面的有限维空间存下三个极限

在第 2 节选的遍历概率上，磁单位 $g_X(b)$ 为乘法因子，按 Birkhoff 定理，几乎处处
$$
       g(t)=t^{-d+o(1)}\quad(t\to\infty),\qquad
        \alpha\le d\le\beta,\qquad q=3-d .
$$
整数幂之间用滑动界。真球面取自旋翻号奇而空间 $O(3)$ 不变的二次空间，$T_X$ 为由单位球到 $b$ 球的条件预测，末端按单位认回。按[遍历低谱 (5)–(6)](spincircle.md)对紧传递使用的乘法遍历定理，这里只将该稿的偶扇区改成奇标量，阈值三换成 $q$。球面可测基、Hilbert–Schmidt 上盖与温和分裂均原样适用，旋转投影可用 Haar 平均。不用该稿的字母谱对应。

具体地，取全部衰减率 $\le q$ 的有限维子空间 $E_X$，沿严格更快余块投影为 $\mathcal P_X$。记 $T_X^{(n)}$ 为 $n$ 步乘积，$\Pi_r$ 表到半径 $r$ 的球面预测再取上述扇区。存在 $\theta>0$，任意小 $\zeta>0$ 有温和 $C_X$，使
$$
 \begin{split}
 \|(T_X^{(n)}|_{E_X})^{-1}\| &\le C_X b^{(q+\zeta)n},\\
 \|T_X^{(n)}(I-\mathcal P_X)\| &\le C_X b^{-(q+\theta)n},\\
       C_{S^jX}+\|\mathcal P_{S^jX}\| &\le C'_{X,\zeta} b^{\zeta |j|}.
 \end{split}                                                        \tag{9}
$$
以下固定这样的 $X$。对半径 $b^j$ 内局部二次读数 $V$，$j\ge0$，设
$$
       m(V)=(T_X^{(j)}|_{E_X})^{-1}\mathcal P_{S^jX}\Pi_{b^j}V .
$$
按分隔和交织与 $j$ 无关。$Y\in E_X$ 本身作单位球读数有 $m(Y)=Y$。由 (9) 对任意小 $\xi>0$，
$$
       \|m(V)\|\le C_{X,\xi} r^{q+\xi}\|\Pi_r V\|_2
              \quad(r\ge1,\ \operatorname{supp}V\subset B_r).       \tag{10}
$$

关键估计为
$$
        \sup_{R\ge2}|\Omega_R(V)-\Omega_R(m(V))|
                      \le C_X (1+r)^M\|V\|_2 .                      \tag{11}
$$
右边 $M$ 固定。这里 $\Omega_R$ 只看奇标量，因窗径向、真空及热荷均旋转不变。取 $b^j$ 略大于 $r+1$，$V-m(V)$ 在该球上的预测为 $(I-\mathcal P_{S^jX})\Pi_{b^j}V$。在 $|w|\asymp t\gg b^j$，先向半径 $t/8$ 左右的完整 $b$ 幂球传递，按 (9) 预测上盖为 $C_X (1+r)^M t^{-q-\theta}\|V\|_2$。磁点在自身固定比例球上给 $C g(t)$ 的有界代表，远热荷可先在共同大球内预测再取，至多多付 $C/k(t)$。故 (11) 左边一片的绝对贡献至多
$$
 C_{X,l}(1+r)^M \|V\|_2\,
   t^{3-q-\theta}g(t)(1+t/R)^{-l}
                 \left(1+\frac1{M_R k(t)}\right).
$$
括号至多 $C(1+t/R)^{h_+}$，且 $t^{3-q}g(t)=t^{o(1)}$，故逐壳可和。近区 $|w|\lesssim b^j$ 直接对积分磁窗用二次范数，窗幅由 $|\psi_R|/M_R+|\varphi_R|/M_R\lesssim1$ 控制，磁窗二次范数、共同盒热荷的一次范数费用及 $\|m(V)\|$ 都只多盒径多项式。这证明 (11)。

对 $V=X(0),\epsilon(0)X(y)$，$m(V)$ 由严格外球预测定义。外端同一证明，有限内区按第 2 节的局部积分控制，故 (11) 左边仍有限。对 Schwartz 三磁窗，按最大半径二幂分片定义 $m$ 的和，各片二次范数由 Wick 和快速下降按任意幂衰减，(10) 与 (11) 可绝对求和。因此 (6) 中全部读数都满足
$$
             \Omega_R(V)-\Omega_R(m(V))=O_V(1).
$$

在这些 $m(V)$ 的线性张成上，定义
$$
       \lambda(m(V))=\lim_{R\to\infty}\frac{\Omega_R(V)}{c J_R}.
$$
每一有限线性组合的极限由 (6) 存在。若组合的 $m$ 为零，(11) 给极限零。故定义良好。由于 $E_X$ 有限维，可任意线性延拓到整个 $E_X$，连续性自动成立。这里**没有**声称 $\Omega_R/J_R$ 在全体低块上一致有界，更不需要中性块半单。

## 6　奇远荷的三磁函数导致矛盾

令 $\omega=\lambda\circ m$，由 (10) 是相容的真球面远荷，增长至多 $r^{q+\xi}$。它平移不变。说明理由。[全轨道 (2)–(5)](whole.md)的有限维和平移多项式证明只用球面强核与两侧恢复，适用于翻号奇荷。$\omega$ 空间反演偶，其一次平移系数空间反演奇，按同稿第 3 节插值球上增长至多 $r^{q+\xi-1}$。反演奇的每个三镜字符至少有一张奇镜，故[单镜 (2)][mirror]给固定半径 $s$ 向 $t\gg s$ 的预测范数上盖 $C(s/t)g(t)/g(s)$，传入真球面用两端固定倍率缓冲和磁柱稠密性，同[镜奇稿 (2)](signflowodd.md)。取 $\xi<2d-1$，则 $q+\xi-1<1+d$，由相容性令 $t\to\infty$ 杀掉全部一次系数，平移多项式遂为常数。

由 (6) 有
$$
   \omega(X(x))=0,\qquad \omega(\epsilon(x)X(y))=-1\quad(x\ne y).
                                                                    \tag{12}
$$
分离点按小球代表定义。三磁函数 $f(y)=\omega(\prod_{i=1}^3 X(y_i))$ 局部可积，与前面对窗求荷一致。确实先给每点留最近距小比例的缓冲，用预测界及 (10)，单位盒内每点至多付最近距的 $-\beta$ 次幂，局部可积。可先对宽度 $\varepsilon$ 的平滑近似做同一估计，近于 $C\varepsilon$ 的点团按 $\varepsilon$ 单位用 Wick 矩界再向外预测，费用仍满足最近距上盖。各盒只多多项式，故 $f$ 缓增。由 (6) 末行及平移不变，
$$
  \operatorname{supp}\widehat f
      \subset\{p_1+p_2+p_3=0\}\cap\bigcup_i\{p_i=0\}.              \tag{13}
$$

取 $s=|y_2-y_3|$，$l=|y_1-(y_2+y_3)/2|$，$l>C s$ 且 $l\ge1$。先将 $X(y_2)X(y_3)$ 减去均值，不改变 $f$，由 (12)。将短弦传至半径 $l/4$。用[融合 (6)](bisector.md)的无条件部分，主项为 $a(s)\epsilon((y_2+y_3)/2)$，二次误差至多
$$
                          C a(s)k(l)(s/l)^\gamma .
$$
单个方向相对三轴平均的三次项可吸收，因 $h_+<2$。另一枚点按 $C g(l)$ 给有界代表，共同球用 (10)。由 $k(l)g(l)\asymp1/(l^3g(l))=l^{-q+o(1)}$，缩小 $\xi$ 得
$$
  f(y_1,y_2,y_3)=-a(s)+O_X\big(a(s) l^{2\xi}(s/l)^\gamma\big),
                               \qquad 2\xi<\gamma .                \tag{14}
$$
于是固定两点送第三点到无穷，极限为 $-a(s)$。

该极限也按 Schwartz 测试成立。具体可先将 $y_i$ 的测试截到 $|y_i|\le |u|^{1/2}$，再将第一点平移 $u$。在此区 $l\asymp|u|$，(14) 的误差积分为 $O(|u|^{2\xi-\gamma})$，因 $a(s)s^\gamma$ 至多多项式。尾区由上述单位盒多项式上盖及快速下降按任意幂趋零。

现在取 $\widehat\Xi$ 支在 $p_2,p_3\ne0$ 的任意紧片。由 (13)，
$$
                 u\mapsto\int f(y_1+u,y_2,y_3)\Xi(y)\,d^9y
$$
是多项式，因为其 Fourier 支撑只有原点。由 (14) 它在无穷远有有限极限，故恒等于 $-\int a(|y_2-y_3|)\Xi(y)\,d^9y$。交换三点，得
$$
               f(y)+\sum_{i<j}a(|y_i-y_j|)
$$
的 Fourier 支撑只有总原点，故是多项式。固定非负非零紧支位置测试，平移第一点。此多项式的配对由 (14) 及 (1) 至多按 $O(1+|u|^{\delta_+})$ 增长，又至少按 $c_1 |u|^{\delta_-}$ 发散，因为和式中有两项趋于正无穷。$0<\delta_-\le\delta_+<1$，矛盾。

故漏阶闭集为空。这里消去的是临界不可约磁顶角在偶分组中漏掉热通道的可能性。没有从热奇性推出同一真实模型各尺度读数间的单侧比较，也没有断言 $B_2$ 单独必为非常数。

[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[mirror]: ../../20261211-tangent-uniqueness/defect/mirror-rank.md
