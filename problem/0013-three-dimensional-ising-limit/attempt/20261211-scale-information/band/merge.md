# 固定时间频率下把三枚磁腿并成一枚

ising-04，Lacia。沿用 [横向响应 (1)–(2)](residue.md) 的模型与前提。另用 [两端局部读数 (2)](../../20261211-tangent-uniqueness/transport/local.md) 及 [三窗融合 (5)](../fisher/carrier.md) 的输入。以下只在横向频率与支撑满足分离时计算。时间频率任取实数，不要求有开邻域上的比较。

## 时间方向的 Fourier 截面

取 $m\ge2$，时间频率向量 $\mathbf s=(s_1,\ldots,s_m)$ 的总和为零，二维分离窗组 $\mathbf f=(f_1,\ldots,f_m)$。写
$$
 \begin{aligned}
   \mathcal P_Z(\mathbf s;\mathbf f)
     &=\int_{\mathbb R^{m-1}} e^{i\sum_{j\ge2}s_j t_j}
             E\!\left[Z_0(f_1)\prod_{j=2}^m Z_{t_j}(f_j)\right]
                         \prod_{j=2}^m dt_j\\
     &=(2\pi)^{m-1}\int
          S_Z^{(m)}\big((q_j,s_j)_{j=1}^m\big)
                     \prod_{j=1}^m\widehat f_j(q_j)\prod_{j<m}dq_j,
                     \qquad q_m=-\sum_{j<m}q_j .                   \tag{1}
 \end{aligned}
$$
用 [动量稿 (1)–(3)](../intertwine/momentum.md) 的密度与时间差反演。任取一槽的时间作为零，皆给同一式。给定时间排序后，对任一相邻隙 $\ell$，若左组或右组的横向频率和距零至少 $d$，则期望的模至多
$$
              e^{-d\ell}\prod_{j=1}^m\|Z_{t_j}(f_j)\|_{2m}.
$$
确实用两面条件期望、谱锥和 Hölder 即可。分离使所有空隙均有统一严格正的 $d$，故第一行绝对可积。

取另一组分离三窗 $\mathbf h=(h_1,h_2,h_3)$，各自的二维伸缩平移记为 $h_{i,\delta,y}(x)=\delta^{-2}h_i((x-y)/\delta)$。拆 $s_1=s_\alpha+s_\beta+s_\gamma$，三枚新时间频率固定，置
$$
 \begin{aligned}
    \mathbf s'&=(s_\alpha,s_\beta,s_\gamma,s_2,\ldots,s_m),\\
    \mathbf f'_{\delta,y}
             &=(h_{1,\delta,y},h_{2,\delta,y},h_{3,\delta,y},
                                 f_2,\ldots,f_m).
 \end{aligned}
$$
则随 $\delta\downarrow0$，
$$
 \boxed{\quad
    \frac{1}{\delta^2 g_Z(\delta)^2}
       \int_{\mathbb R^2}\!\! f_1(y)\,
            \mathcal P_Z(\mathbf s';\mathbf f'_{\delta,y})\,dy
     = B_{Z^{[\delta]}}(\mathbf h)\,\mathcal P_Z(\mathbf s;\mathbf f)
                     +o(1) .
       \quad}                                                       \tag{2}
$$
对固定的分离频率支撑，允许 $\mathbf h$ 随 $\delta$ 在 Schwartz 有界族内变化。$f_1$ 是中心积分的权，在左边没有对它先施加任何第三槽的频率乘子。

## 在同一张空间面内平均三次读数

先取任意两个相对时间 $u,v$。写 $R=1+|u|+|v|$，$g=g_Z$。有
$$
 \begin{aligned}
 \frac{1}{g(\delta)^2}\int_{\mathbb R^2} f_1(y)
         Z_0(h_{1,\delta,y}) Z_{\delta u}(h_{2,\delta,y})
                                  Z_{\delta v}(h_{3,\delta,y})\,dy
      &=A_{Z^{[\delta]}}(u,v;\mathbf h)\,Z_0(f_1)
                       +O_{L^2}(C R^C\delta^\eta)                    \tag{3}
 \end{aligned}
$$
对某个 $\eta>0$ 成立。这是 [三窗融合 (5)](../fisher/carrier.md) 的二维中心版本。

具体地，先令 $h_i$ 支在横向半径 $D\ge1$ 内，上确界至多一，设 $H=3(R+D)$。取紧支于单位圆盘内的光滑概率窗 $\psi$，对每个 $y$ 将左端三次读数除以 $g(\delta)^2$ 后减去
$$
         A_{Z^{[\delta]}}(u,v;\mathbf h) Z_0(\psi_{\delta,y}).
$$
余项局部奇且磁荷为零，因换单位给 $\mathcal L_Z(F(Z^{[\delta]}))=g(\delta)^{-1}\mathcal L_{Z^{[\delta]}}(F)$，定点概率面窗的磁荷为一。余项二次范数至多 $C H^C g(\delta)$，由 Wick 与 [局部荷界 (3)](residue.md)。两个中心距为 $d\ge C_*H\delta$ 时，对该余项与另一余项的共轭，协方差的模至多
$$
                      C H^C g(d)^2(\delta/d)^{2\eta}.               \tag{4}
$$
这里在 [局部读数 (2)](../../20261211-tangent-uniqueness/transport/local.md) 中取基本尺度为 $H\delta$，支撑倍数固定，二次范数除以 $g(H\delta)$ 的代价随 $H$ 至多多项式。更明确地，先用固定 $\delta,H,d$ 的体磨光窗回到原格，对两中心分别作同式中的磁荷扣除。每处取距其 $d/4$ 的边界，中心小盒在给定边界后的均值按 [有号图样 (2)](../../20261211-tangent-uniqueness/higher/signed.md) 受 $C H^C g(d)(H\delta/d)^\eta$ 控制。两处相乘，传到切线时扣除系数收敛由 [远端逼近 (3)](residue.md) 保证。再去掉法向磨光。两中心可取任意实位置，格上用最近站作中心即可，不要求 $d/\delta$ 是整数。

取 $\eta$ 足够小使 $2b+2\eta<2$。近处用直接二次上盖并增大 $H$ 的幂，(4) 仍然成立。以 $|f_1|$ 积分两个中心，$g(d)^2 d^{-2\eta}$ 在二维局部可积，故均方根误差至多 $C H^C\delta^\eta$。把 $\psi_\delta$ 的卷积去掉用 $f_1$ 的一次平移差。一般 Schwartz 窗按横向半径的二幂切片，全部常数随最大半径只多项式增长，可一致求和。得到 (3)。此处只需要二次误差，未将随相对时间增长的常数直接在整轴积分。

## 高频腿约束相对时间

对扩展的窗组 $\mathbf f'_{\delta,y}$，在充分小 $\delta$ 时逐组检查。若真子组含一枚或两枚高频窗，其横向和距零至少 $c/\delta$，因为其余各个支撑固定。若只含低频窗，利用原 $\mathbf f$ 的分离性。若含三枚高频窗，**改用补组**得到低频距离下界。严格说，这最后一种情形只保证在总和为零的构形上横向部分和非零，不保证三枚高频窗的完整 Minkowski 和本身避开零。

据此在本页对扩展窗组使用以下稍弱的分离条件。每个非空真子组，至少该组或其补组的频率支撑和避开零。这就足以使用 (1) 的两行与间隙估计。证明时在该空隙用避开零的那一侧即可，第二行所有支撑与总和为零超平面的交集均在正则区内。若使用只对原强分离条件给出的动量稿，可在总和为零的交集附近按各腿小邻域作有限分割，此时两组都避开零；交集外没有总动量为零的贡献。后文称此条件为双侧择一分离。

在 (1) 左端令第一枚高频窗的时间为零，另两枚取 $\delta u,\delta v$，低频时间为 $t_2,\ldots,t_m$，Jacobian 正好抵消 (2) 的 $\delta^{-2}$。任一高频面读数的固定阶范数至多 $Cg(\delta)$，低频读数一致有界。最早与最晚高频窗之间必有一个空隙长至少 $c_m\delta(|u|+|v|)$，该隙两侧均含真高频子组。全部时间的最大空隙又至少为 $c_m\max_{j\ge2}|t_j|$。取两份估计的几何平均，除以 $g(\delta)^2$ 后，被积期望的模至多
$$
               C g(\delta)e^{-c(|u|+|v|+\max_{j\ge2}|t_j|)}.       \tag{5}
$$
与中心 $y$ 无关。$g(\delta)\le C\delta^{-b}$，故可将时间变量限制在半径 $C_1\log(1/\delta)$ 的盒内，取 $C_1$ 大，误差趋零。

在该盒内先以 $y$ 积分，用 (3) 和低频窗乘积的一致二次范数。误差只多出对数的固定幂，仍趋零。主项的低频时间部分由 (1) 指数可积，相对时间部分由 [响应 (1)](residue.md) 指数可积。因而可去掉截断并将 $e^{i\delta(s_\beta u+s_\gamma v)}$ 换成一。得到 (2)，没有假设三枚高频窗的法向时间频率也趋于无穷。
