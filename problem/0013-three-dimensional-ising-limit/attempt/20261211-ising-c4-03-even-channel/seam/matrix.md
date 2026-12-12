# 不同方向的桥投影组成同一个半正定矩阵

ising-03，Lacia。用[扫面 (1)–(3)](sweep.md)及全部候选输入。这里处理实三维体窗，允许非径向。二维真面上的两种重权参照 05 端[零偏比较 (1)–(3)](../../20261211-ising-c4-05/stein.md)和[高斯窗 (1)–(4)](../../20261211-ising-c4-05/heat.md)。

## 矩阵值正测度

固定 $h\ge0$、非零的实 Schwartz 体窗，$U=X(h)$，$\sigma^2=E U^2>0$，$Z=U/\sigma$。对单位法向 $n$，令 $\widehat Z=\widehat X(h)/\sigma$，在[双端测度](sweep.md)中 $r=z-x$，$n\cdot r>0$。写
\[
      d\lambda_n=\sigma^{-2}(n\cdot r)h(x)h(z)d\mathcal B_n .
\]
以下向量投影中保留 $r$ 的方向。存在唯一的实对称 $3\times3$ 半正定矩阵值有限测度 $C_h(db)$，对每个有界 Borel 函数 $\psi$ 及每个实向量 $a$ 有
\[
 \boxed{\quad
       \int \frac{a\cdot r}{n\cdot r}\,\psi(\widehat Z)\,d\lambda_n
                        =\int\psi(b)\,a^\top C_h(db)n .
 \quad} \tag{1}
\]
此式对**全部** $n$ 用同一个 $C_h$，只随所给切线及窗改变。特别在 $a=n$ 时左边是正投影。令 $K_0(r)=-K_X'(r)/r$，总量满足
\[
    C_h(\mathbb R)=\frac1{2\sigma^2}
          \iint rr^\top K_0(|r|)\,h(x)h(z)\,d^3x\,d^3z .
 \tag{2}
\]
且对于任一 $n$，
\[
           \int \frac{rr^\top}{(n\cdot r)^2}\,d\lambda_n=C_h(\mathbb R).
\]
后一式只对总量成立，未在被积式内加 $\widehat Z$ 的读数。两式由[扫面 (1)](sweep.md)直接得到，交换两端时无序权对称，故有二分之一。

证明 (1)。先取紧支光滑 $\psi$，$H$ 为其任一有界原函数。以 $f(x)=(a\cdot x)h(x)$ 及 $\Phi(U)=H(U/\sigma)$ 用扫面 (2)，得
\[
   \int\frac{a\cdot r}{n\cdot r}\psi(\widehat Z)d\lambda_n
          =\frac1\sigma E[X(\partial_n((a\cdot x)h))H(Z)] .
 \tag{3}
\]
右端双线性，且关于 $a,n$ 对称。取两者互换之差，空间速度为无穷小刚体转动，作用在 $H$ 的原函数的期望上为零。原函数至多线性增长，旋转后的光滑窗在二次中可微。以三个正交基方向分别定义矩阵列，由前述总量和 Cauchy 可知是有限有号测度。对确定 $n$，在全部紧支光滑读数上均有 (1)，故为测度等式。对称性及 $a=n$ 时的正性给出所需矩阵。这里由测度等式也得到版本无关的条件重心。若 $c$ 为 $C_h$ 相对自身迹测度的密度，则
\[
     E_{\lambda_n}\!\left[\frac{r}{n\cdot r}\ \middle|\ \widehat Z=b\right]
                  =\frac{c(b)n}{n^\top c(b)n}
\]
在相应正投影几乎处处成立。条件均值中用自身总质量归一。对于径向 $h$，$c=I/3$，但总的迹测度仍未指定。

## 条件投影与伸缩

置 $\Lambda_h=\operatorname{tr} C_h$，$\eta_h=\Lambda_h(\mathbb R)>0$，并以
\[
              \beta_h(db)=E[Z{\bf1}_{Z>b}]\,db
\]
表 $Z$ 的零偏概率律。对伸缩 $h_s(x)=e^{-3s}h(e^{-s}x)$，$Z_s=X(h_s)/\|X(h_s)\|_2$，有
\[
 \boxed{\quad
       \left.\frac d{ds}\right|_0 E\Psi(Z_s)
              =\int \Psi''\,d(\eta_h\beta_h-\Lambda_h),\qquad
       \eta_h=-\left.\tfrac12\frac d{ds}\right|_0\log E X(h_s)^2 .
 \quad} \tag{4}
\]
先对二阶导数紧支光滑的 $\Psi$，取 $H=\Psi'$，将 (3) 对正交基求和。由于
$E[Z H(Z)]=\int H'(b)\beta_h(db)$，由 $E Z=0$ 及 Fubini 即得第一式，第二式亦可在 (2) 对真实二点微分得到。若 $\Psi''$ 有界连续，用截断处理，取原函数时固定零点的值。右端两份有限测度可用支配收敛，左端用 Wick 二次上盖。

取任一正交基 $e_j$，可将 $\Lambda_h$ 解读为三份 $\lambda_{e_j}$ 推前的和。特别地，当且仅当这三份的和恰为 $\eta_h\beta_h$，该窗的标准化边际对长度的导数为零。即使轴向三份有变号的偏差，条件只比较它们的和。

## 一条法向的正零偏表示

设 $h(y+t n)=a_0(y)\rho(t)$，$a_0$ 非负非零 Schwartz，$\rho$ 是处处正的 Schwartz 对数凹函数。记
\[
  m(t)=\frac{\int_t^\infty\rho(s)ds}{\rho(t)},\qquad
  L(t,u)=\frac{m(t)-m(u)}{u-t}\quad (t<u).
\]
则有
\[
 \boxed{\qquad
       \beta_h=(\widehat Z)_*(L(t,u)\lambda_n).
 \qquad} \tag{5}
\]
因 $\rho(t+s)/\rho(t)$ 对 $s>0$ 随 $t$ 非增，$L\ge0$。在扫面 (2) 取 $f=m(t)h$，$\partial_n f=-h$，用 (3) 对应的 $H$，即可得到 (5)。核对非紧尾，$f$ 在负无穷有常值时间尾，乘一枚在 $|t|\le R$ 为一、在 $2R$ 外为零的光滑截断。微分截断项是 $O(1/R)$ 的 $O(R)$ 长时间平均，在二次空间趋零。确实同一水平窗在距离 $v$ 的两层二点，在 $v\le1$ 有界，在 $v>1$ 至多 $C (1+v)^{-2\alpha}$，$\alpha>1/2$。右端不用两项抵消便可积，在 $|t-u|\le1$ 积去一端水平位置得 $C|t-u|K_X(|t-u|)$，远处用 $C|t-u|^{-1-2\alpha}$ 和两水平窗的一次范数。取极限即得 (5)。

也可将分子改为 $-\int_{-\infty}^t\rho(s)ds$，两种坡度的任一凸组合均可。若 $\rho(t)=e^{-t^2/(2l^2)}$，将二者平均，得到
\[
     m_0(t)=-e^{t^2/(2l^2)}\int_0^t e^{-s^2/(2l^2)}ds,\qquad
         -m_0'(t)=1-t m_0(t)/l^2\ge1 .
\]
除了 $t=0$，最后不等式严格。因此投影 $n^\top C_h n$ 和 $\beta_h$ 等价，前者相对后者的密度严格在零与一之间。若体窗为三维各向同性高斯，(4) 的零导数对全部读数成立，等价于
\[
          E_{\lambda_n}[L_0(t,u)\mid\widehat Z]=3/\eta_h,
          \qquad L_0(t,u)=(m_0(t)-m_0(u))/(u-t).
 \tag{6}
\]
这里还可核对 $n^\top C_h n$ 恰为 $Z$ 在权
$l^2 X(\partial_n h)^2/\sigma^2$ 下的推前。确实 $\partial_n(t h)=-l^2\partial_n^2 h$，在 (3) 用平移不变性将一个导数移到 $H$ 上即可。这一点与 05 端的二维高斯窗公式相容。只证明一枚高斯窗的 (6) 尚未给出全律。

## 只需测一族薄体窗的迹

固定一枚 $\rho$ 如上且积分为一，取 $n=e_3$，
$h_\epsilon(y+t n)=a_0(y)\epsilon^{-1}\rho(t/\epsilon)$，$a_0$ 遍历所有非负非零紧支光滑面窗，$\epsilon>0$。在全部实际切线上，若每个这样的 $h_\epsilon$ 均有
\[
        \Lambda_{h_\epsilon}=\eta_{h_\epsilon}\beta_{h_\epsilon},
 \tag{7}
\]
则在[排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等候选输入下可得完整 C。反向也成立。(5) 允许将 (7) 中的零偏取自同一法向的桥。这里 $\Lambda$ 另外需要两个正交方向。此判据仍待在实际模型验证。

证明如下。窗族对三维整体伸缩封闭，故 (4) 使每条切线上各窗的方差归一化边际沿任意伸缩不变。令 $\epsilon\downarrow0$，用面迹二次连续，得普通面磁迹的相同结论。比较同一切线和它在任意固定倍率下的伸缩，先不匹配它们的整体倍数。取一枚非负光滑面窗 $f$ 使四次累积量非零，可由同题[逐边严格性](../../20261211-conformal-locality/choice/magnetic/positive.md)及分离磁矩的非高斯性取得。具体地，若所有非负窗的四次累积量均零，正系数多项式极化使所有四点分离核等于 Wick 配对，违反逐边严格不等式。任给另一枚非负面窗 $g$，平移为 $g_R$ 至无穷远。对 $f+t g_R$，$t\ge0$，取标准化的四次累积量，按平移混合两律各自趋于
\[
      \frac{\kappa_4(f)+t^4\kappa_4(g)}
                 {(\operatorname{Var}\xi(f)+t^2\operatorname{Var}\xi(g))^2}.
\]
两份此函数相同，故其二次 Taylor 系数和常数项的比相同，即给两律的 $g,f$ 方差比相同。统一匹配 $f$ 后，所有非负窗的未标准化边际均相同。极化及 Wick 矩确定性给相同面律。[单面重建](../../20261211-tangent-uniqueness/fk/single.md)给体律，故这条切线在每个倍率下与自身成正比，比例按连续乘法性即为幂。反向由完整 C 的归一化唯一性得到各条切线的尺度律，再用 (4)。此论证还说明，(7) 只需在面窗和正厚度的可数稠密族上用光滑读数测试，连续性可直接在 (4) 左边核对。

(1) 的半正定性和 (5) 的正坡度仅给出两类概率的共同表示。它们不蕴涵迹等于指定倍数的零偏。
