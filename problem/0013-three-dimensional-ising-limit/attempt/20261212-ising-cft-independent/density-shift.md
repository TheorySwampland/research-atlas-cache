# 在双粒子阶保留完整的谱密度差

沿用[实际零场压力组合 (1)](second.md)及其全部前提，取[局部核引理](short-kernel.md)的 $\chi$ 和 $W=\lceil L^6\rceil$。在非真空偶扇区，用[低能修正 (2)、(4)](low-trace.md)的 $\Pi=\mathbf1_{[2m,2m+\delta]}(H)$ 和 $Q=1-JJ^*$。仍写 $E_*(K)=\sqrt{4m^2+|K|^2}$，$K$ 在方块平移的基本区域内，$J_K,h_K,c_K$ 见[相对迹 (1)–(2)](relative.md)。取足够小的 $\delta>0$，使所有 $h_K(q)<2m+2\delta$ 的相关自由壳都在 $\chi=1$ 的内区，且相应质量只处在[低端完备性](complete.md)和[角核](repulsive.md)的范围。窗外的自由能量延拓可取更高。

对支在 $(2m-\delta,2m+\delta)$ 内的光滑紧支 $f$，定义
$$
 \begin{split}
    \Theta_K(f)={}&
        \operatorname{Tr}\left[J_K^* f(H_K)J_K-
                   c_K^2 f(h_K)\mathrm{Sym}\right]\\
           &+\operatorname{Tr}\left[\Pi_K Q_K\Pi_K f(H_K)\right].
 \end{split}
 \tag{1}
$$
这是对几乎处处 $K$ 定义的有限阶分布，有可积的分布范数上盖。右边两行分别取迹；第一行的差要保留。$E_*(K)$ 以下为零。在第二行用到的投影上界只要覆盖 $f$ 的有效能量支撑即可。

设 $\psi$ 是这样一枚测试且在 $2m$ 附近为一。有 $\eta>0$ 使
$$
       \boxed{\quad
           \mathcal D_t(L)=-2\int \Theta_K(\psi(E)e^{-LE})\,d\bar K
                                         +O(e^{-(2m+\eta)L}).
                       \quad}
 \tag{2}
$$
此前[相对迹 (2)](relative.md)将 (1) 第二行的贡献也估入了误差，这一次两行均保留至严格指数余量。

## 光滑谱函数的迹

对第一行取固定大时间 $T$ 的有界转移 $P=e^{-TH_K},\,d=e^{-Th_K}$，令 $g(p)=f(-\log(p)/T)$。对 $p=0$ 附近先取零。更一般可取任一固定紧区支撑的 $C^{b}$ 函数 $g$，$b$ 充分大。由[离谱公式 (1)–(2)](trace-resolvent.md)，对 $z$ 在固定复紧集、$\operatorname{Im} z\ne0$，
$$
   \|J^*(z-P)^{-1}J-c_K^2(z-d)^{-1}\mathrm{Sym}\|_1
                               \le C(1+|\operatorname{Im} z|^{-3}).
 \tag{3}
$$
确实 $D$ 光滑可迹，$J^* B$ 亦然，$B$ 本身为 Hilbert–Schmidt，故 $B^* R(z)B$ 用两个 Hilbert–Schmidt 因子即可。$z$ 的乘子上盖都用谱定理。对 $g$ 令
$$
       \widetilde g(x+iy)=\varphi(y)
            \sum_{j=0}^{b-1}\frac{(iy)^j}{j!}\,g^{(j)}(x),
$$
$\varphi$ 为近零等于一的固定光滑截断。则 $\bar\partial\widetilde g$ 在小 $y$ 处为 $O(\|g\|_{C^b}|y|^{b-1})$，取 $b\ge5$。将标量 Cauchy–Green 公式
$g(p)=-\pi^{-1}\int\bar\partial\widetilde g(z)/(z-p)\,d^2z$
对两份谱积分相减，(3) 保证在迹范数收敛并得第一行的统一有限阶上盖。第二行由[低谱迹类 (2)](low-trace.md)即可。$E_*$ 以下无谱用[双粒子谱界](trace-resolvent.md)，相应低能区以外的 $K$ 上两行均为零。对相对迹核的定义可取一个共同全测集，先对可数稠密测试及预解式取版本再按上述界延拓。

现在第一行中无限面热迹可直接用 $g(p)=p^{L/T}$，只读 $p\in[0,1]$。在 $p=0$ 处以零接至负轴，$L$ 大时固定 $b$ 次光滑。谱外的 $p>e^{-2mT}$ 部分可以改动。将未用 $\psi$ 的整份和带 $\psi$ 的相减，只须取 $(1-\psi(-\log p/T))p^{L/T}$ 在 $p\le e^{-2mT}$ 上的限制，它在上端一段恒零，可在更大 $p$ 处取零。其 $C^b$ 范数至多 $C e^{-(2m+\eta)L}$，减小 $\eta$ 以支付固定的 $L$ 多项式。第二行改为带 $\psi$ 的误差也有同样积分上盖。

## 从真格压力到两行

按[三迹消去 (1)](second.md)取 $W=\lceil L^6\rceil$，时间 $L$ 的偶热迹保留；$W$ 改成较高次幂只增加多项式费用。按恒等式 $1=Q_W+\mathcal J_W\mathcal J_W^*$ 分成两份。

* 第一份用[真实低能闭合 (4)](low-trace.md)，即给 (1) 的第二行积分至指数余量。这里没有在连续谱上把 $Q$ 取为零。
* 第二份和两个自由项合算，按[原空间四阶配对 (3)–(6)](relative.md)给出 (1) 的第一行积分。核实误差现在是指数小。面读数半径 $W/100$ 的截断误差由[快速尾 (2)](short-kernel.md)至多 $C e^{-c\sqrt W}$，直径超过 $W/4$ 的无限面累积量和亦用 $C e^{-c\sqrt{|r|}}$ 求和。共同图表误差仍为 $C e^{-cW}$。无限面单带的离散 Fourier 余项可用 $C e^{CL-c\sqrt{|r|}}$ 控制，因 $\chi^2$ 为二阶 Gevrey，$e^{-L\omega(p)}$ 的固定小复邻域上盖至多 $e^{CL}$，按[同一阶数的分部积分](short-kernel.md#把读数尾改成半径平方根的指数)。故 (4) 的周期像误差均为严格更小的指数。$\chi^4$ 换为 $\chi^2$ 时只在离零有正距处改动，亦有余量。

恢复 $-2$ 因子并使用上节的能量截断即得 (2)。上述换算没有直接令两个本来不可迹的自由、实际项分别取迹。
