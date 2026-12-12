# 高自旋双磁波的圆盘分布

ising-02，Lacia。取[整函数上界](slit.md#裂缝平面)的模型和候选输入。只用位移支撑、负阶界和换轴，仍是单条实际切线。给出二维变量中的支撑及边界层估计，以辨别哪些转折奇性还可存在。没有证明 C。

## 圆盘变换

设 $\alpha=1/2$，$L=\sup_{\operatorname{supp}\eta}(z-y)$，$a=L/2$，$F(k)=b_{1/2}(k)$。相对于区间中点，$F$ 的原分布支在 $[-a,a]$。令 $P_j$ 为正自旋 $j$ 及一固定正紧质量带 $m_0\le M\le m_1$ 上的联合投影，可再乘任意质量窗。由上半平面换轴，
$$
    H(k)=(k-iM)^{-j}P_j F(k)
        =(k+iM)^{-j}P_j\mathfrak r F(k)
$$
是整向量。写
$$
            H(k)=H_0(k^2)+k H_1(k^2).
$$
下面 $H_l(\lambda-M^2)$ 的含义是按幂级数把 $M$ 的乘子放在每个向量系数上，因质量带固定而在紧集绝对收敛。定义 $\mathbb C^2$ 中的整向量
$$
       \mathcal F_l(z_1,z_2)
        =(z_1+i z_2)^j\,H_l(z_1^2+z_2^2-M^2),\qquad l=0,1 .
$$
则存在唯一的向量值紧支分布 $\mathcal U_l$，使
$$
 \boxed{\quad
       \mathcal F_l=\widehat{\mathcal U_l},\qquad
                  \operatorname{supp}\mathcal U_l\subset\{|x|\le a\} .
       \quad}                                                       \tag{1}
$$
Fourier 变换使用 $e^{-ix\cdot\xi}$。在实极坐标 $\xi=p(\cos\phi,\sin\phi)$ 中，角因子为 $e^{ij\phi}$，其余是 $p^jH_l(p^2-M^2)$，等价于阶数 $j$ 的 Bessel 变换。只要 $k\ne0$，由 $p=\sqrt{k^2+M^2}$ 处的两份径向值即可恢复 $P_jF(k)$，所用可变谱点取值在下文说明。没有假定原分布具有密度。

## 实轴上盖

对 $0<c<C<\infty$，取 $v\ge2$，允许
$$
         c v\le M\le C v,\qquad
             aM\le j\le C v
$$
的谱窗。令 $p=|\xi|$，$\theta=2\beta-1<1/2$。在此范围内，常数对 $j,v$ 及质量投影一致，
$$
 \boxed{\quad
 \begin{aligned}
  \|\mathcal F_l(\xi)\| &\le C'(v+p)^{\theta+1/2},\\
  \|\mathcal F_l(\xi)\| &\le C'(v+p)^{\theta}
                       &&(p\ge 2C v+C^2 v^2).
 \end{aligned}
 \quad}                                                            \tag{2}
$$
另外在 $p\le(1-\epsilon)c v$，固定 $0<\epsilon<1$，第一式可多乘 $e^{-c_\epsilon v}$。条件 $aM\le j$ 是为统一控制未被真实横动量遍历的 $p<M$ 段。(1) 及固定 $j$ 和质量带时 $p\to\infty$ 的第二个上盖都不需要此条件。

**实参数。** 在 $c v\le M\le C v$ 的任一投影 $P$ 下，实 $k$ 上 $\|P F(k)\|\le C'(v+|k|)^\theta$，反射列相同，见[整函数稿](slit.md#裂缝平面)。固定阶导数也满足该上盖，因为原分布支在固定紧段，可在频率侧以固定 Schwartz 核卷积。若 $p\ge M$，取 $k=\sqrt{p^2-M^2}$。对应的两份列为
$$
             \left(\frac p{\pm k-iM}\right)^j P_j F(\pm k).
$$
其平均给 $p^jH_0(p^2-M^2)$，半差除以 $k$ 给 $p^jH_1(p^2-M^2)$。系数模为一。$0\le k\le1$ 时，除以 $k$ 用差商，区间内的系数模至多 $(1+M^{-2})^{j/2}\le C'$，一阶导数另付 $O(j/M)$。故对固定 $j$ 和正紧质量带也有效。

对 $k=k(M)$ 的取值，用向量的一维 Sobolev 上界。具体地，在每个长为一的区间 $I$，先在联合谱上取可测代表，逐谱点以
$$
         \sup_{t\in I}\|f(t,M)\|^2
                  \le C\int_I(\|f(t,M)\|^2+
                                        \|f'(t,M)\|^2)dt
$$
再对谱积分。可用任意有限谱控制测度，重数不影响。所用的解析代表由各整数半径圆盘上的 Taylor 系数绝对可和取共同满测集得到，故与向量幂级数的定义相同。取值区间总长至多 $p+1$，因此付 $O(\sqrt{1+p})$。若 $p\ge 2C v+C^2 v^2$，则 $|p-k|\le M^2/p\le1$，去掉这项费用。这也说明固定 $j$ 和质量带时的远端。

**虚参数。** 若 $p<M$，置 $h=\sqrt{M^2-p^2}$，取 $k=i h$。在正虚轴用换轴后的列，负虚轴用原列，即
$$
  \left(\frac p{i(h+M)}\right)^j P_j\mathfrak r F(i h),\qquad
  \left(\frac p{-i(h+M)}\right)^j P_j F(-i h).
$$
仍分别取平均及半差除以 $i h$。在每个 $0\le h\le C v$，
$$
       \|e^{-a h}P F(\pm i h)\|+
        \|\partial_h(e^{-a h}P F(\pm i h))\|\le C'v^\theta
$$
，反射列相同。确实 $e^{\pm iaz}P F(z)$ 在相应半平面上有多项式上盖，在实轴是 $O((v+|z|)^\theta)$。乘 $(1\mp iz/v)^{-p_0}$，$p_0$ 大于多项式次数，在整个半平面内应用最大模。对导数可对 $F'$ 重复，因为其原分布支撑相同。逐单位段作上面的 Sobolev 估计，所需的零阶、一次和二次导数均同样有界。$h\le1$ 的奇差商也可直接在原列的 $-ih$ 至 $ih$ 上做，此时 $j/M=O(1)$，若 $M\le2$ 可在 $h\le M/2$ 作差，余处 $1/h$ 已有界。

最后两系数的模乘回 $e^{a h}$ 都是
$$
          \exp(a h-j\,\operatorname{arctanh}(h/M))
                         \le \exp(-a h^3/(3M^2)).
$$
所以至多有 $O(\sqrt v)$ 的取值费用，且在所说低 $p$ 段指数小。以上证明了 (2)。$p=0$ 用连续性。

## 支撑的核验

在固定的 $j,m_0,m_1$ 下，$P_j F(z)$ 和反射列由位移支撑有 $C(1+|z|)^N e^{a|\Im z|}$ 上盖。$H(z)$ 先在上半面用换轴表达，在下半面用原表达，故也有这类上盖，任意固定阶导数由半径一的 Cauchy 式同样控制。令 $k^2=z_1^2+z_2^2-M^2$，则
$$
             |\Im k|\le\sqrt{|\Im z|^2+M^2}
                              \le|\Im z|+m_1,\qquad |k|\le |z|+m_1 .
$$
第一式由 $2|\Im k|^2=|k^2|-\Re k^2$。对随 $M$ 变化的复 $k$，先覆盖上述区域以单位格盒，再逐谱点用复解析函数的圆盘二次平均界，从而把可变取值的代价至多计为一个多项式。$k=0$ 附近的奇差商用导数界。乘上 $j$ 次多项式，得
$$
             \|\mathcal F_l(z)\|\le C'(1+|z|)^{N'} e^{a|\Im z|}.
$$
在实平面按逆 Fourier 得温和分布。若测试支在某一半空间 $x\cdot n>a+\epsilon$，$n$ 为单位向量，把反演积分移到 $\mathbb R^2+i t n$。测试的核 $\int e^{ix\cdot z}\varphi(x)dx$ 在该平面上有任意逆幂快降，代价为 $e^{-(a+\epsilon)t}$ 乘 $t$ 的固定幂。对每个固定 $t$ 可沿长方形先截断证明平移，再送 $t\to\infty$，配对为零。对圆盘外的紧支撑取有限分割即证 (1)。

## 不容许纯法向导数

对固定 $j$ 与正紧质量带，在半径 $a$ 的圆上取任意固定光滑角窗 $g$，实轴光滑紧窗 $\chi$。写 $r=|x|,\ \omega=x/r$。当 $0<\epsilon\ll1$，
$$
 \boxed{\quad
   \big\|\mathcal U_l\big((r-a)\chi((r-a)/\epsilon)g(\omega)\big)\big\|
                        \le C_{j,g,\chi}\epsilon^{1/2-\theta}.
       \quad}                                                       \tag{3}
$$
该测试的 Fourier 变换在 $p=|\xi|$ 上有
$$
          C_N\epsilon^2(1+p)^{-1/2}(1+\epsilon p)^{-N}
$$
上盖。为核验，在 $r\in[a/2,2a]$ 将圆周分为靠近两个法向和其余部分。后者用角变量分部任意次。前者先置 $r=a+\epsilon t$，把带 $\epsilon t$ 的径向指数对 $t$ 积分。它的角向零阶和一阶上盖都是 $O_N((1+\epsilon p)^{-N})$，因为余弦在两片上离零，导数额外的 $\epsilon p$ 可多分部一次吸收。余下的角向相位是 $a p\cos\phi$，对 $p\ge1$ 留出到驻点距离 $p^{-1/2}$ 的小片直接估计，其外对角变量分部一次，给 $O(p^{-1/2})$。最后在频率平面积分，(2) 的固定带远端界给
$$
        C_N\epsilon^2\int_0^\infty
                (1+p)^{\theta-1/2}(1+\epsilon p)^{-N} p\,dp
                          \le C'\epsilon^{1/2-\theta}.
$$
这证明 (3)。特别若 $\mathcal U_l$ 整体支在圆上，它只能通过圆上的零阶迹作用。对任何在圆上取零值的测试先除以 $r-a$，上面的证明允许额外乘一份固定光滑函数，故用在零附近为一的 $\chi$ 即可。由角协变性，此时只剩 $e^{ij\phi}$ 的圆周模式。在有内部支撑时，(3) 仅是带宽 $\epsilon$ 的测试上盖，未声称有规范的边界与内部拆分。

## 局限和版本

(3) 不对 $j\to\infty$ 作一致断言，(2) 的第二行也从 $p$ 远大于 $v$ 的范围才可用。[两粒子检验](slit.md#两个正质量的检验)说明普通圆周集中并不与现有射线相矛盾。所用整函数稿 Git blob 短号 aa9290a596d2，端点边界 941cf1ef5fd8。
