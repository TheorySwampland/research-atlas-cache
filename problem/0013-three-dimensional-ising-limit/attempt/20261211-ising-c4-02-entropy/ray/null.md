# 单磁压力在类空传递一侧的极限

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线 $X$，$K_X(1)=1$。采用[传递稿的两磁腿全光线](../glide/transfer.md#两磁腿的全光线)、[逐纤维剖面 (1)](../balance/ward.md)、[真实二阶矩](../review/orbit.md)、08 的[实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[全光线](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)与 t16w [磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)及各自上游作为候选输入。以下不要求[迹三点的双前锥谱](../glide/trace.md)，也不对类光面本身直接作分布限制。条件推导，待独立复核。

## 结论

采用度规 $(+,-,-)$。在两枚未来类时磁腿 $k_1,k_2$ 上，用
$$
 \begin{gathered}
  k=k_1-k_2,\qquad P=k_2,\qquad m_i=\sqrt{k_i^2},\qquad
  s=k^2=-u^2<0,\qquad d=P\cdot k=(m_1^2-m_2^2+u^2)/2 ,\\
  d\omega_m(k)=d^2\mathbf k/k^0 .
 \end{gathered}
$$
三点 $\langle\Omega,X(y)T_{\mu\nu}(x)X(z)\Omega\rangle$ 的核 $V_{\mu\nu}$ 配相位 $e^{-ik_1\cdot y+ik\cdot x+ik_2\cdot z}$ 和两份 $d\omega_{m_i}$，无另置的 Fourier 常数。两个磁质量变量由核本身以分布方式计入。置
$$
      S_{\mu\nu}=2s V_{\mu\nu}-(s\eta_{\mu\nu}-k_\mu k_\nu)
                                  \eta^{\alpha\beta}V_{\alpha\beta}.
$$
这是[传递稿 (6)](../glide/transfer.md#只读去掉标量改进的部分)的无迹组合，消去任意标量改进。取 $P$ 静止系，空间一轴沿 $\mathbf k$。在质量正内紧段上，下式按质量分布成立，对每个 $u>0$ 取连续代表，
$$
 \boxed{\qquad
   \frac{S_{11}-S_{22}}{|\mathbf k|^2}
        =\frac1{4\pi^2}\left(m_2^2-\frac{d^2}{u^2}\right)
                    J^*\mu(e^{iu\tau})J
        \ \xrightarrow[u\downarrow0]{}\ H_X .
       \qquad}                                                       \tag{1}
$$
这里 $J$ 为单磁内部等距嵌入，$\mu$ 为内部位置读数，$H_X$ 精确为[窄对角带 (1)](../glide/diagonal.md)的压力核，包含对角项。若记
$$
 I[\bar f g]=\int\bar f g\,d\rho_X,\qquad
 B[\bar f g]=\langle\Lambda Jf,\Lambda Jg\rangle,\qquad
 \Delta_m=m_1^2-m_2^2 ,
$$
方括号内 $\bar f g$ 代表 $\overline{f(m_1)}g(m_2)$，则
$$
       H_X=\frac{m_2^2 I}{4\pi^2}+\frac{\Delta_m^2 B}{32\pi^2}.
                                                                    \tag{2}
$$
特别在两枚不交质量窗上，只余第二项。(1) 未宣称 $V$ 或者其迹有普通的类光限制。

## 守恒与全光线

在 $s<0$ 写
$$
 \begin{gathered}
   \pi=P-(d/s)k,\qquad E=\eta-kk/s,\\
                     V=C\,\pi\pi+D\,E .
 \end{gathered}
$$
并置表示张量积。守恒消去 $k$ 的纵向分量，静止系内固定 $\mathbf k$ 的空间反射消去平面外的一次分量。余下恰有上述两个系数。实时间的空间反射直接由欧氏空间反射及有序解析延拓而来。系数是 $(m_1,m_2,u)$ 的分布。这可先在 $P$ 的静止标架拉回，再转动 $\mathbf k$。此处 $|\mathbf k|^2=d^2/m_2^2+u^2>0$，故坐标光滑，两个质量和 $u$ 互相独立。更显式地，在固定 $m_1,m_2$ 时，$P$ 静止系内的 $k_1^0=(m_1^2+m_2^2+u^2)/(2m_2)$ 对 $u$ 的导数为 $u/m_2>0$。核按两份 $d\omega$ 的广义函数读，变换坐标时测度本身的 Jacobian 不并入上述系数。

取未来零轴 $n,\bar n$，$n\cdot\bar n=1$，以及单位空间横轴 $e$，写
$$
      k_i=a_i n+b_i\bar n+v_i e,\qquad
      a_i=(m_i^2+v_i^2)/(2b_i),\qquad
      d\omega_{m_i}=db_i\,dv_i/b_i .
$$
在 $b_1=b_2=b>0,\ v_1-v_2=u>0$，$V_{nn}=b^2 C$。这个限制无需任何一腿的类空传递假设，因在该面上 $(m_1,m_2,\sqrt{-s})=(m_1,m_2,v_1-v_2)$ 本身是三个独立的坐标。具体可在邻域内把 $v_1$ 换成 $\sqrt{-s}$，其对 $v_1$ 的导数在该面上为一。补上 $b_1-b_2$ 等闲变量后，分布可以直接取 $b_1-b_2=0$，对零轴的小旋转也光滑。

按传递稿两磁腿全光线的接口，先在方向及小法向位移上磨光，用外磁点的谱支撑从相反楔片延拓到全部外点。在 $u>0$ 的内紧片由上一段的限制可去方向平均，法向测试给的共同因子在各小片可取为非零。光向坐标积分给 $2\pi\delta(b_1-b_2)$。取横向测试满足 $g(y)=(2\pi)^{-1}\int e^{ity}\widehat g(t)\,dt$，$\widehat g$ 支在正内紧段，故横向积分另给 $\widehat g(u)$。于是应力侧的核按 $db\,dv_1\,dv_2$ 为
$$
             \frac{2\pi}{b^2}\widehat g(u)V_{nn}.
$$
算子侧为 $b\mu(g(Y+\tau))$，$Y=i\partial_v$，$e^{itY}$ 将输入横动量 $v_2$ 搬到 $v_1=v_2+t$。对单磁波，外测度 $db\,dv/b$ 抵消 $b$，核即
$$
            \frac{\widehat g(u)}{2\pi} U(u),\qquad
                         U(u)=J^*\mu(e^{iu\tau})J .
$$
故 $C=U(u)/(4\pi^2)$。全程只在 $u>0$ 取消测试，$U$ 的弱连续性给出该处的连续代表。

## 空间二次角项

由 $E$ 的迹为二，$D$ 项消失，得到
$$
 S=C\left[2s PP-2d(Pk+kP)-(s m_2^2-d^2)\eta+
                         (m_2^2+d^2/s)kk\right].
$$
$P$ 静止系落到 $S_{11}-S_{22}$ 时只有最后一项保留，空间差给 $|\mathbf k|^2$。故 (1) 首个等式成立。余下用
$$
         m_2^2-d^2/u^2
           =m_2^2-\Delta_m/2-u^2/4-\Delta_m^2/(4u^2),
         \qquad U(u)=I-\tfrac12u^2 B+o(u^2) .
$$
第二个展开由内部位置的一阶矩为零和二阶矩为 $\Lambda^2$，先在光滑磁质量窗上用支配收敛。余项除以 $u^2$ 后由两槽 $\|\Lambda Jf\|\|\Lambda Jg\|$ 的固定倍数控制，在正紧质量段由磁质量稿的图连续性给统一有限阶半范数。对任一联合光滑紧窗取乘积 Fourier 展开，故也按分布收敛。代入用 $\Delta_m I=0$ 即得 (2)。与窄带稿比较，参考型 $\mathcal D_0[\bar f g]=\int \bar f'g'\,d\rho_X$ 满足
$$
        \Delta_m^2\mathcal D_0=-8m_2^2 I ,
$$
因其在光滑核上取 $\partial_{m_1}\partial_{m_2}$ 后沿对角积分。因此 (2) 恰等于 $-\Delta_m^2(\mathcal D_0-B)/(32\pi^2)$。这也和 08 [有序压力 (2)](../../20261211-ising-c4-08-even-spectrum/charge/flux.md)的系数相符。

## 适用范围

由[快速短距异质量传递 (1)](transfer.md)，在其快速支且 $X\ne Q$ 的假设下，(1) 的极限在文中给出的每一对不交窗的乘积邻域内必不恒为零。这里可在邻域内除以 $\Delta_m^2$。对角附近不能这样除。若要用[窄对角带判据 (3)](../glide/diagonal.md)得到 C，仍需在固定 $u\downarrow0$ 极限之后得到窄带小量，不能将 $u$ 直接取成质量带宽。

所用 Git blob 短号为传递稿 2fbc3f865e91、窄带稿 a885f9c466d4、08 实时间 f0ebc07f1990、全光线 f946d3e9d223、有序压力 3ed19c768bc7、快速支 fe37965fb031。
