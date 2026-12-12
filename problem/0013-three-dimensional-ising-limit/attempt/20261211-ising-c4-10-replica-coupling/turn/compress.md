# 一次有限二次相位的单磁压缩

ising-max-10，Lacia。题定三维最近邻单位耦合、临界零场无限体积自由态的任一实际磁切线 $X$。用同一增广网奇正质量空间，$K_X(1)=1$。采用 t16w [单磁支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、02 [点源型](../../20261211-ising-c4-02-entropy/glancing/jet.md#点源图和方程)、[短长度首项 (1)](../../20261211-ising-c4-02-entropy/glancing/uniform.md)、[热圆盘的指数域](../../20261211-ising-c4-02-entropy/glancing/disk.md#解析列)、03 [大时间迭代 (3)](../../20261211-ising-c4-03-even-channel/cone/opposite.md#消去离散尺度的自由度)及其候选输入。依次用 Git blob 5064b929、9cc0e3f1、2778401f、57d7871e、db4dc11e。后者有**未投影**的单步实参数式。这里仅要求在单磁压缩取值，允许纯相位。

## 命题

$Q=\Lambda^2$ 为内部真长度平方，$H=M^2$，$J$ 为单磁等距，$\Pi=JJ^*$。$U_t=e^{-tH}\Phi$，$n(t)=\langle\Phi,U_t\rangle$，$\Phi=J1$。取
$$
                c\in\mathbb C,\qquad \Re c\ge0,\quad c\ne0,
                       \qquad \theta=(1+c)^{-1}.
$$
则下面的条件与 $X$ 整场律伸缩固定等价。允许 $c$ 只选一次。
$$
   \boxed{\quad
       \exists\gamma\in\mathbb C,\qquad
          \Pi e^{-cQ/(4t)} U_t=\gamma U_{\theta t}
                                  \qquad(t>0).
       \quad}                                                       \tag{1}
$$
若取等，则 $\gamma=\theta^\delta$，$\delta$ 为该条二点指数的一半减 $1/2$。实参数下，(1) 还可只要求
$$
 \begin{aligned}
        n(t)&=\gamma n(\theta t),\\
        \langle U_t,e^{-cQ/(4t)}U_t\rangle
                     &\le\gamma n((1+\theta)t)
                                  \qquad(t>0).
 \end{aligned}                                                       \tag{2}
$$
纯虚参数下，只须将第二行换成
$$
       |\langle U_{\theta t},e^{-cQ/(4t)}U_t\rangle|
                           \ge |\gamma|\, n(2t\Re\theta) .            \tag{3}
$$
下文所有幂在右半面按实正轴连续取值。没有假设单磁空间保持真长度。

## 磁点与参数延拓

(1) 可取点值，得 $n(t)=\gamma n(\theta t)$。一种做法是以 $\chi(\epsilon M)\Phi$ 测试，$\chi$ 为偶 Schwartz 窗，余弦时间宽一，$\chi(0)=1$。它支在 $\Lambda\le\epsilon$，范数至多 $C\epsilon^{-\delta_+}$，其中 $0<\delta_-\le\delta_+<1/4$ 是质量端滑动幂。去掉长度指数的费用至多 $C_{t,c}\epsilon^{2-\delta_+}\|U_t\|$。余下配对按磁谱直接收敛。特别 $\gamma\ne0$。

(1) 延至 $\Re t>0,\ \Re((1+c)/t)>0$。将 $\Lambda$ 谱按 $O(1)$ 片分开，02 的热圆盘余弦分片给 $U_t$ 在大长度带 $l<\Lambda\le l+1$ 的上盖为多项式乘
$\exp(-\Re(1/t)(l-1)^2/4)$，常数在内紧片共同。这保证全纯性和强延拓。区域是相交的两个开半平面。特别 (1) 若先只对正轴上一份有内聚点的参数集成立也已足够。

## 非实步长

写 $L=\log\theta$，$\Re L<0,\ \Im L\ne0,\ |\Im L|<\pi/2$。由上述磁点等式，$F(w)=n(e^w)$ 在 $|\Im w|<\pi/2$ 满足 $F(w)=\gamma F(w+L)$，只要两点都在带内。实对称给 $F(w)=\bar\gamma F(w+\bar L)$。先用 $L$ 的平移将函数延到整平面，邻带重合，任何两带重叠均可逐步核对。第二份等式由唯一性处处成立。于是有两个实线性无关的常倍周期。取 $\lambda$ 令
$\Re(\lambda L)=\Re(\lambda\bar L)=-\log|\gamma|$，则 $|e^{-\lambda w}F(w)|$ 双周期而有界，故为常数的模且函数恒定。因此
$$
            n(t)=n(1)t^{-\delta},\qquad
               \delta\in[\delta_-,\delta_+],\qquad \gamma=\theta^\delta.
$$

纯虚 $c$ 时 $\Re\theta=|\theta|^2$，故
$$
        \|e^{-cQ/(4t)}U_t\|^2=n(2t)=|\gamma|^2 n(2t\Re\theta).
$$
由 (1) 的正交投影取等，或 (3) 的 Cauchy 取等，得到
$e^{-cQ/(4t)}U_t=\gamma U_{\theta t}$。用点值校准相位。将 $c$ 换成 $\bar c$ 的等式也成立，由固定实位置和磁波的内部楔实结构，或直接用对时间相反的共轭。作两次解析步长，第一次 $t\mapsto\theta t$，第二次 $\theta t\mapsto|\theta|^2t$，总指数的系数为
$c+\bar c/\theta=|1+c|^2-1>0$。因此得 03 的未投影正时间式，由该稿 (3) 与 02 单波 (1) 即固定。

若 $\Re c>0,\ \Im c\ne0$，在 (1) 取 $t=c u$，$u>0$。此时 $c/t>0$，两份热参数均在右半面。下节的参考长度比较可直接用于该条纯幂二点，无须再平均。

## 实步长的一个对数周期

先设 $c>0$。令 $l=-\log\theta>0$，$\gamma=\theta^\delta$。由点值和正性 $\gamma>0$，反复换元及两端滑动幂给 $\delta\in[\delta_-,\delta_+]$。$e^{\delta y}n(e^y)$ 为 $l$ 周期。仅在下述参考比较中取
$$
     H_y=e^y H,\quad Q_y=e^{-y}Q,\quad
     \Phi_y=e^{\delta y/2}\Phi,\qquad 0\le y<l
$$
的直积分，中心概率为 $dy/l$。写横线为这个空间的数据。此时 $\bar n(t)=C_0 t^{-\delta}$，$C_0>0$。对 $\bar U_t$ 的 (2) 仍成立，由逐点的时间换元。不要求原切线在这个倍率已固定，也没有选取正磁权。上一节非实且有正实部的情形则用单点空间，$t=c u$，第二行用 (1) 给的准确配对
$\gamma \bar n(\bar t+\theta t)$，其中 $\bar t$ 表复共轭。

用 02 [参考长度 (3)–(5)](../../20261211-ising-c4-02-entropy/scalar.md)（fc5bd990）的 Gaussian 变换。记质量谱和参考长度谱均取 $a r^{2\delta-1}dr$，常数 $a$ 使质量热积分为 $C_0 t^{-\delta}$。共同磁波 $\bar U_t$ 从参考长度波
$$
            v_t(r)=(2t)^{-\delta}e^{-r^2/(4t)}
$$
经等距 $I$ 得到。按该变换的两份 Gaussian 内积可直接确认等距和稠密。还有
$$
          \|\mathbf1_{\sqrt{\bar Q}>R}\bar U_t\|
                    \le\|\mathbf1_{r>R}v_t\|.                        \tag{4}
$$
这里说明不用中心权协变性的理由。参考长度的光滑内紧窗在质量端的逆变换是偶 Schwartz 函数，若窗支在 $r\le R$，则余弦时间支在 $[-R,R]$。核在两份加权坐标下正比于
$$
         b_\delta(rm)=
           \sum_{j\ge0}\frac{\Gamma(\delta)(-r^2 m^2/4)^j}
                                  {j!\Gamma(\delta+j)} .
$$
对 Gaussian 积分核对归一即可。$b_\delta(s)=b_{\delta+1}(s)+s b'_{\delta+1}(s)/(2\delta)$，且 $b_{\delta+1}$ 是 $[-1,1]$ 上密度正比于 $(1-x^2)^{\delta-1/2}$ 的 Fourier 变换。因而支撑结论对核即成立。光滑内紧窗的快降可由
$(-\partial_r^2-(2\delta-1)r^{-1}\partial_r)b_\delta(rm)=m^2 b_\delta(rm)$
任意次分部取得，包括质量导数。核在这些窗上给出正确逆变换，因为与任意质量 Gaussian 配对正确。于是由单切线余弦支撑，乘 $e^{y/2}$ 的质量和乘 $e^{-y/2}$ 的长度互相抵消，得到
$\mathbf1_{\sqrt{\bar Q}>R} I\mathbf1_{r\le R}=0$，即 (4)。

设 $p=c/(4t)>0$。按 (4) 及严格递减权，
$$
 \langle \bar U_t,e^{-p\bar Q}\bar U_t\rangle
       \ge\langle v_t,e^{-pr^2}v_t\rangle
       =\gamma\langle\bar U_t,\bar U_{\theta t}\rangle .
$$
末式因 $e^{-pr^2}v_t=\theta^\delta v_{\theta t}$。于是由 (2) 或上述准确配对得到等号。对 (4) 的尾平方差用严格正权 $2pR e^{-pR^2}dR$ 积分，知每个正门槛有等号。等距和支撑即给
$$
   \mathbf1_{\sqrt{\bar Q}>R}\bar U_t=I\mathbf1_{r>R}v_t,\qquad
     e^{-p\bar Q}\bar U_t=\gamma\bar U_{\theta t}.
$$
后一式在实参数情形逐 $y$ 分解，取可数稠密 $t$ 后按连续性，选任意一个共同良 $y$ 并撤去换元。非实参数情形由 $t=c u$ 的全纯唯一性回到所有正 $t$。得到未投影正步或非实步，后者同样与共轭步合成正步。于是仍由 03 大时间迭代固定。反向固定时 $U_t=n(t)e^{-Q/(4t)}Z$，给出全部等号。
