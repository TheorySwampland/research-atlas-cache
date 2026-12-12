# 单磁零长度分量的跨尺度可和性

Lacia，ising-06，2026-12-11，第一版。已复核非中心点的热参数，保留无量纲长度 $D$。沿用[两磁点波的内部长度](position.md)、[剪切势与半圆周值](disk.md)及其中所列候选输入。另用本端[位置零集 (2)](../scalar/atom.md#一枚位置)、07 的[逐切线质量支撑 (1)、(6)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)和 02 的[调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)。以下为这些输入下的条件论证。

## 结论

固定单位轴距二点为一的任意实际切线 $X$。在[半圆盘稿](disk.md)的两套外部规范下，单磁嵌入 $J$ 采用 $db\,dk/b$，真实谱为
$$
       K_X(r)=\frac{2\pi}{r}\int e^{-rM}\,d\rho_X(M).
$$
写 $g_L(M)=e^{-L M^2}$，$\Lambda=\sqrt{\mu(x^2)}$ 为实际内部长度，$P_0=\mathbf1_{\Lambda=0}$。定义
$$
           n_X(L)=\sqrt L\,K_X(\sqrt L),\qquad
           a_X(L)=\frac{\|P_0 Jg_L\|^2}{n_X(L)},\qquad L>0 .
$$
设 $\delta_-=\alpha-1/2>0$、$\delta_+=\beta-1/2<1/4$ 为严格滑动幂减去半。则有仅依赖统一输入的常数 $C$ 使
$$
 \boxed{\quad
       \sup_{X,\ L_*>0}\ 
       \sum_{j\in\mathbb Z}a_X(2^jL_*)^{\,7/(4\delta_-)}\le C .
       \quad}                                                       \tag{1}
$$
因而在每枚切线上 $a_X(L)$ 于 $L\to0$ 和 $L\to\infty$ 都趋于零。对任意伸缩不变概率，几乎每枚切线上有 $P_0 J=0$。这里的零长度是实际的零谱空间，未将其同正长度侧的位置原子混同。所用[位置零集 (2)](../scalar/atom.md#一枚位置)恰给
$$
          \mu(e^{iqx})\ \rightharpoonup\ P_0
                            \qquad(q\to+\infty)                      \tag{2}
$$
于单磁所在的内部空间。该处只需内部型饱和及质心公式，原稿的证明不限制翻号。

本结论并不排除一枚非回归切线在某些有限尺度有零长度分量。伸缩不变概率的结论也不能直接套到 t13t 的一般磁权概率。

## 指数补偿的质量能量

下文固定 $q>0$。取 07 的真实剪切波
$$
      Z_{-q}=Z-v_{-q},\qquad Z=J_t1,\qquad
      v_{-q}=J_t\frac{q^2}{M^2+q^2}+J_w\frac{q M}{M^2+q^2}
$$
只在 $\Lambda>0$ 局部读取。取固定装置 $\chi\in C_c^\infty((1/2,2))$，$0\le\chi\le1$，在 $1$ 的某邻域恒为一，且 $\sum_{j\in\mathbb Z}\chi(2^{-j}x)^2=1$ 对 $x>0$。可取在 $[3/4,3/2]$ 恒为一、支在 $(2/3,5/3)$ 的光滑函数，再除以全部二倍移位平方和的平方根。置
$$
   V_{q,L}=\chi(\Lambda/(qL))e^{q\Lambda}Z_{-q},\qquad
              e_q(L)=q^{-3}\|M V_{q,L}\|^2 .
$$
有
$$
 \boxed{\begin{aligned}
     \|V_{q,L}\|^2&\le C q^3 L &&(q^2L\ge 8),\\
     \sum_{j:\ q^2L_j\ge8} e_q(L_j)&\le C
                       &&(L_j=2^j L_*,\ L_*>0).
 \end{aligned}}                                                     \tag{3}
$$

先说明精确指数。设 $a\ge 2/q$，则
$$
               \|\mathbf1_{\Lambda>a}Z_{-q}\|
                         \le C\sqrt q\,e^{-qa}.                      \tag{4}
$$
由 07 的正长度公式 (6)，可在 $\Lambda>a$ 上将 $Z_{-q}$ 表为三半阶变换和正弦变换的真实质量波。两份参考长度函数除固定常数分别为 $(s^{-1}+q)e^{-qs}$ 和 $-q e^{-qs}$，可同时乘一枚在 $s\ge a$ 为一、在 $s\le a-1/q$ 为零的光滑截断。变换核均有界，故变换后的质量函数模至多 $Ce^{-qa}$。对余弦或正弦项再作一次分部积分，截断后长度函数的一阶导数绝对积分至多 $Cqe^{-qa}$。三半阶变换的 $\sin(ms)/(ms)$ 项直接用 $s\ge1/q$。于是质量函数模至多 $Ce^{-qa}\min(1,q/m)$。由 $\rho_2([0,T])\le CT$ 分段积分即得 (4)。即使真实剪切质量谱奇异，也没有损失指数系数。

记 $d\tau_q(\lambda)=e^{2q\lambda}d\|\mathbf1_{\Lambda\le\lambda}Z_{-q}\|^2$，准确含义是将正长度上的局部平方谱测度乘以 $e^{2q\lambda}$。由 (4)，任一 $a\ge 3/q$ 的长 $1/q$ 区间 $[a,a+1/q]$ 上有 $\tau_q$ 质量至多 $Cq$，左端可能的原子可先把门槛略向左移。因此对 $R\ge 8/q$，
$$
                    \tau_q([R/2,2R])\le Cq^2R .                     \tag{5}
$$
取 $R=qL$ 得 (3) 首行。

还需带符号的一阶交叉项。对任意 $b\in C_c^\infty(0,\infty)$ 实值有
$$
       \boxed{\quad
         \|M b(\Lambda)e^{q\Lambda} Z_{-q}\|^2
            =\int\big(b'(\lambda)^2+q(b^2)'(\lambda)\big)
                                                    d\tau_q(\lambda).
             \quad}                                                  \tag{6}
$$
先核对长度乘子的图域和二重对易子。取 $p_n(x)=x^2\chi_0(x/n)^2$ 如[位置稿 (4)](position.md#二次剖面的截断)，$A_n=\mu(p_n)$。对实光滑紧支 $f$ 有 $\Gamma_{f(A_n)}=f'(A_n)^2\Gamma_{A_n}$，其中
$$
            \Gamma_{A_n}=\mu((p_n')^2)-\mu(p_n')^2\le C A_n .
$$
在共同交换表示中 $A_n\to\Lambda^2$，$\Gamma_{A_n}\to4\Lambda^2$，用 $|p_n'|\le C|x|$ 和质心零。为保留等式，可对 $f(A_n)-f(A_j)$ 用同一型公式，右侧为条件方差
$$
       \operatorname{Var}_{\mu}\big(f'(A_n)p_n'-f'(A_j)p_j'\big).
$$
逐谱点趋零，且由前述界一致有界。令 $D=f(A_n)-f(A_j)$。对 $v\in\operatorname{Dom}M^2$，
$$
         \|MDv\|^2=\Re\langle M^2v,D^2v\rangle+
                                      \langle v,\Gamma_Dv\rangle
                       \longrightarrow0 .
$$
一致一阶图界及稠密性把强图收敛推到 $\operatorname{Dom}M$。故 $\Gamma_{b(\Lambda)}=b'(\Lambda)^2$ 对所用正长度紧支函数成立，取 $f(a)=b(\sqrt a)$ 于 $a>0$，在负轴补零即可。

再用 02 的调和近似 $Z_{-q,\epsilon}$，将 $J_t$ 和 $J_w$ 两行的质量函数同乘偶截断 $H(\epsilon M)$，其余弦原像在固定小尺度内，$H(0)=1$。$(M^2+q^2)Z_{-q,\epsilon}$ 支在 $\Lambda\le C\epsilon$。确实两项是 $J_t[M^2H(\epsilon M)]$ 与 $-q J_w[MH(\epsilon M)]$，分别由三半阶和正弦支撑。对 $g=b\,e^{q\,\cdot}$，当 $\epsilon$ 足够小时，型恒等式给
$$
     \|M g(\Lambda)Z_{-q,\epsilon}\|^2+
           q^2\|g(\Lambda)Z_{-q,\epsilon}\|^2
                       =\|g'(\Lambda)Z_{-q,\epsilon}\|^2 .
$$
对两个足够小的截断之差亦然。正长度紧带上有强收敛，故以差式得到左端图收敛。去掉截断，展开 $g'$ 后恰好消去 $q^2 b^2$，即得 (6)。

在 (6) 中取 $b_j(\lambda)=\chi(\lambda/(qL_j))$，对任意相邻有限段求和。由 (5)，平方导数项逐段至多 $C q^2/(qL_j)$，在 $q^2L_j\ge8$ 上的和至多 $Cq^3$。而 $q\sum_j(b_j^2)'$ 在有限段的两端之外恒为零，在每端只占有界个二倍区间，其绝对值至多 $Cq/(qL_j)$。仍由 (5)，每端贡献至多 $Cq^3$。除以 $q^3$，用左边非负取极限，得到 (3) 第二行。若先逐项取交叉项的绝对值，此处会失去可和性。

## 从偶剪切波读奇磁波

以下先固定 $L>0$，令 $q\to+\infty$。取三个无量纲坐标 $u,v,U$，分别在 $-1,1,0$ 的小邻域内。物理坐标与几何量为
$$
 \begin{gathered}
      y=qL u,\qquad z=qL v,\qquad Y=qL U,\\
      R=v-u,\qquad w=(U-u)/R,\qquad \theta=w(1-w),\\
      D=\sqrt{(U-u)(v-U)}=R\sqrt\theta,\qquad
      \lambda=qL D,\qquad r=qL R,\qquad l_0=\frac{\sqrt\theta}{2R}.
 \end{gathered}
$$
小邻域取成固定乘积盒，使 $\chi(D)=1$。记 $\ell_q=A-V_{-q}$ 为[半圆盘 (8)](disk.md#两个极化的消元)中两磁点波与 $Z_{-q}$ 的配对密度。这里 $V_{-q}$ 是该稿的标量配对，与本页向量 $V_{q,L}$ 不同。取
$$
        C_X(a,b)=\langle P_0Jg_a,P_0Jg_b\rangle .
$$
在上述小盒上有分布极限
$$
 \boxed{\quad
       e^{q\lambda}\ell_q
          \longrightarrow
       \frac{2\pi l_0}{L}(1+i\partial_U D)^2\,
         C_X\left(\frac{LD}{2w},\frac{LD}{2(1-w)}\right).
       \quad}                                                        \tag{7}
$$
被取极限的分布已按 $y,z,Y=qL(u,v,U)$ 作拉回。$C_X$ 是实核，因内部反酉实结构保持长度和实磁质量波。

先由[半圆盘 (8)、(10)](disk.md#两个极化的消元)得到
$$
           \ell_q=\frac r{2q^2}(-i\partial_Y+q)^2\Pi_X(q;r,w) .
$$
$B_X(r)$ 的两项精确相抵。把微分移给乘 $e^{q\lambda}$ 的光滑测试，除去 $e^{q\lambda}q^2$ 后，测试被乘以 $(1+i\partial_U D)^2$，其余项在每个固定阶光滑范数为 $O((q^2 L)^{-1})$。这里 $\partial_Y\lambda=\partial_U D$，二阶导数另有 $1/(qL)$。此步只需对无微分的热积分作估计。

在[热积分 (2)](disk.md#坐标和结论)中用 $l=\ell/L$，指数为
$$
         -q^2L\,\varphi(\ell),\qquad
             \varphi(\ell)=R^2\ell+\frac{\theta}{4\ell}.
$$
唯一极小点为 $l_0$，极小值 $D$，$\varphi''(l_0)=2R^2/l_0$。其余内部因子为
$$
  \left\langle Jg_{(1-w)L/(4\ell)},\
                  \mu(e^{iqx})Jg_{wL/(4\ell)}\right\rangle .
$$
固定 $L$ 时，在包含全部极小点的紧区间一致收敛到相应 $C_X$。这是 (2) 及两组质量波的紧性。两端由[磁质量上盖](../../20261211-conformal-locality/light/scalar.md#磁质量)得固定幂控制。可令 $s=q\sqrt L(\ell-l_0)$，小邻域内由统一 Gaussian 上盖取极限，外部利用 $\varphi(\ell)-D=R^2(\ell-l_0)^2/\ell$ 控制。故
$$
     \frac r2 e^{q\lambda}\Pi_X(q;r,w)
       \longrightarrow
           \frac{2\pi l_0}{L}\,
        C_X\left(\frac{LD}{2w},\frac{LD}{2(1-w)}\right)
$$
在小盒上一致。系数来自 $4\sqrt\pi L^{-3/2}$、$\sqrt{l_0}$、$\sqrt{\pi l_0}/(q\sqrt L R)$ 和 $r/2$。这证 (7)。在中心 $l_0=1/8,\ D=1,\ \partial_U D=0$，实部的主系数为 $\pi/(4L)$，两磁质量参数均为 $L$。

## 用质量能量控制配对

取固定实光滑紧支测试 $\eta(u,v)$ 和 $H(U)$，支在上述小盒。写 $\eta_q(y,z)=\eta(y/(qL),z/(qL))$，$H_q(Y)=H(Y/(qL))$。由[位置稿 (1)](position.md#结论)，
$$
 \begin{aligned}
  &\int H(U)\eta(u,v)\,e^{q\lambda}\ell_q\,dU\,du\,dv\\
  &\hspace{28mm}=(qL)^{-3}
            \langle H_q(Y)V_{q,L},\,\zeta_{\eta_q}\rangle .
 \end{aligned}                                                       \tag{8}
$$
应先对有限 $q$ 插入光滑正长度截断 $\chi(\Lambda/(qL))$。在 $\zeta$ 一侧该截断等于一，指数乘子转成 $e^{q\lambda}$。若对 $Z_{-q}$ 采用上文的 $H(\epsilon M)$ 型质量截断，则这些交换先在光滑质量波上实行，随后由 (6) 证明中的图收敛及半圆盘稿的配对识别去掉截断。因而这里没有把正长度局部的 $Z$ 当成全空间向量。

令 $R_0>0$，$R_0 qL\ge1$。在物理谱 $K_*=\sqrt{k^2+M^2}$ 上有
$$
     \|\mathbf1_{K_*\le R_0}\zeta_{\eta_q}\|
          \le C R_0^{-1}K_X(1/R_0)\,(qL)\|\eta\|_2 .                 \tag{9}
$$
这是 t13t [两横窗 (2)–(3)](../../20261211-conformal-locality/shellflux/pair.md#正时间)保留真实二点函数的版本。为核对大横窗的常数，在欧氏阻尼 $1/R_0$ 下，两份相对侧横点核的横向积分至多 $C R_0^{-1}K_X(1/R_0)$。将横距按 $1/R_0$ 向外作二倍分段，因 $2\alpha>1$ 即可求和。原侧或交错侧的分离横窗项只需 $CqL K_X(qL)$，由 $qL\ge1/R_0$ 不超过同一上盖。四点 Wick 和中心化项遂给阻尼向量范数上盖为该量乘 $\|\eta_q\|_2$。纵向动量截在 $[R_0,2R_0]$、$K_*\le R_0$ 时，纵向测度及阻尼有正下界，消去纵向变量即得 (9)。

写 $W_q=H_q V_{q,L}$。由 (3) 与 $k=-i\partial_Y$，
$$
 \begin{aligned}
       \|W_q\|&\le C q^2L\|H\|_2,\\
       \|K_*W_q\|&\le q^2\sqrt L\,\sqrt{e_q(L)}\|H\|_2+
                                                   Cq\,\|H'\|_2 .
 \end{aligned}
$$
在 $K_*\le R_0$ 用 (9)，其上各二倍带在 $W_q$ 侧多用一次 $K_*$。由于 $2\beta<2$，相对上端尺度的级数 $\sum_{j\ge0}2^{(2\beta-2)j}$ 收敛。因此
$$
 |\langle W_q,\zeta_{\eta_q}\rangle|
    \le C qL\|\eta\|_2\,\frac{K_X(1/R_0)}{R_0}
                   \left(\|W_q\|+R_0^{-1}\|K_* W_q\|\right).
$$
对任意固定 $0<\epsilon\le1$，取 $R_0=\epsilon/\sqrt L$。当 $q$ 充分大时 (9) 可用。真实二点的滑动幂给
$$
           R_0^{-1}K_X(1/R_0)
                         \le C n_X(L)\epsilon^{2\delta_-}.
$$
在使 $e_q(L)$ 趋于 $e_*(L)=\liminf_{q\to\infty}e_q(L)$ 的序列上取 (8) 的极限。$H'$ 项因另有 $(q\sqrt L)^{-1}$ 消失。令 $D_X^L$ 表 (7) 右边，则
$$
 \left|\int H(U)\eta(u,v)D_X^L\,dU\,du\,dv\right|
 \le C \frac{n_X(L)}L\|\eta\|_2\|H\|_2\,
       \epsilon^{2\delta_-}
                 \left(1+\epsilon^{-1}\sqrt{e_*(L)}\right).
$$
当 $0<e_*(L)<1$ 取 $\epsilon=\sqrt{e_*(L)}$。若 $e_*(L)=0$ 则令 $\epsilon\downarrow0$；若 $e_*(L)\ge1$ 则用 (3) 的一致上盖并取 $\epsilon=1$。得到
$$
 \boxed{\quad
 \left|\int H(U)\eta(u,v)D_X^L\,dU\,du\,dv\right|
    \le C\frac{n_X(L)}L\|\eta\|_2\|H\|_2\,e_*(L)^{\delta_-}.
 \quad}                                                             \tag{10}
$$

## 读取对角和求和

在 $c$ 的任意固定正紧段上，
$$
       \|Jg_{cL}\|+\|\partial_c Jg_{cL}\|
                           \le C\sqrt{n_X(L)} .
$$
直接由 $e^{-cLM^2}(1+LM^2)\le C e^{-\sqrt L M}$ 及 $K_X$ 的质量规范得到。故 $a=a_X(L)$ 有统一上界。若 $a>0$，在中心 $(-1,1,0)$ 的各坐标半宽 $b=c_0\sqrt a$ 的小盒上，由 Cauchy 不等式和上述导数界，
$$
 \left|C_X\left(\frac{LD}{2w},\frac{LD}{2(1-w)}\right)-n_X(L)a\right|
                 \le C n_X(L)(\sqrt a\,b+b^2).
$$
取固定 $c_0>0$ 充分小，整盒留在原小盒内且此误差至多 $n_X(L)a/2$。同时 $l_0$ 有共同正下界，$1-(\partial_U D)^2$ 有共同正下界。因此 $\Re D_X^L\ge c\, n_X(L)a/L$。在 (10) 中用这三处的非负光滑近似单位，$\|\eta\|_2\|H\|_2\le C b^{-3/2}$。于是
$$
                   a_X(L)^{7/4}\le C e_*(L)^{\delta_-}.
$$
该式在 $a=0$ 时也成立。对任意 $L_j=2^jL_*$，(3) 和非负项的 Fatou 不等式给 $\sum_j e_*(L_j)\le C$，即得 (1)。先固定有限个尺度再令 $q\to\infty$ 即可，不要求在全部尺度上一致取 (7) 的极限。

## 轨道解释

在任意一枚切线上，映射 $\log L\mapsto a_X(L)$ 一致连续。前述导数估计和 $K_X$ 质量规范对归一因子求一次对数导数即得一致 Lipschitz 界。由 (1) 对 $\log L_*\in[0,\log2]$ 积分，$a_X^{7/(4\delta_-)}$ 在整条对数轴可积，故两端趋于零。

若切线随伸缩按 $X\mapsto\sigma_{\log b}X$ 换元，磁质量变为 $bM$，实际长度按相反的比例换元，零长度投影保持。由磁二点规范，推前 $\rho_X$ 时另乘 $(bK_X(b))^{-1}$，$n_X$ 也有同一因子。故
$$
            a_{\sigma_{\log b}X}(L)=a_X(b^2L).
$$
此处按同一增广网的纤维伸缩搬运，所用投影可由长度的有界连续函数取单调极限，因而可测。对任意伸缩不变概率积分 (1)，每一项的积分相同，均只能为零。在可数稠密的 $L>0$ 取共同满测集，再用连续性。所有 $g_L$ 的复张成在 $L^2(\rho_X)$ 稠密，因若一向量正交于它们，乘固定 Gaussian 后给有限复测度，按 $M^2$ 推前的 Laplace 变换恒零。由此 $P_0J=0$ 几乎处处。

即使 $P_0J=0$，仍可能有正长度上的损失。尚未从 (1) 证明 $J^*\Lambda^2J$ 同磁质量导数型相等。

## 版本

本目录位置稿、半圆盘稿均取第一版。相应文件最后提交为本端位置零集 `944a29b3`，07 逐切线质量支撑 `55a268a6`，02 调和近似 `bd98dc04`，t13t 两横窗 `f71d2cad`。其余输入的版本见[半圆盘稿](disk.md#版本)。
