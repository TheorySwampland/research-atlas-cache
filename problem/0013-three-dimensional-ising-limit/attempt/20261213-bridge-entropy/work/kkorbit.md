# 剩下的每一带都是同一个真空波的迟时 boost

采用[曲率稿 (1)–(3)](kktrace.md)、[单带稿 (1)](kklog.md)的候选前提和坐标。为使余项幂小，稍加强迹谱的输入，要求对某 $\zeta\in(0,1/2)$，
$$
           \int_0^\infty(1+M^{2\zeta})|w(M)|^2dM<\infty .           \tag{1}
$$
曲率稿中 $h<5/2$ 的短端充分条件已经给出 (1)。确实用同一质量表示，只须再积 $r^{4-2\zeta}\langle \Theta(0)\Theta(re_1)\rangle$，取 $0<\zeta<5/2-h$ 即可。特别[三球稿 (1)](jrradius.md)的适用范围足够。本页的谱带在实际物理表示或此前同一段直积分上读取，不平均实时间。

## 1　向量公式

取与 02 [高斯两代表 (7)–(8)][two] 同一测试，令 $A$、$D'$ 为原点右楔和对楔中两份有界代表，$x=A\Omega=D'\Omega$。定义
$$
         K_g=i[a,H_g],\qquad U_r=e^{irB},
         \qquad g\in C_c^\infty(\mathbb R;\mathbb R).
$$
任取 $\chi\in C_c^\infty((0,\infty))$。有一枚**与 $A$ 无关**的普通真空波 $\xi_{g,\chi}$ 和 $\epsilon>0$，使
$$
 \boxed{\quad
       \chi(a/N)K_g x
          =(D'-A)\,U_{\log N}\xi_{g,\chi}
                             +O_{x,g,\chi}(N^{-\epsilon})
                \quad(N\to\infty).
       \quad}                                                       \tag{2}
$$
左侧在有限 $a$ 带内取分布的普通向量。为写出波，约定 $\widehat f(q)=\int e^{iqt}f(t)dt$，横向 Fourier 与 $T\Omega$ 的动量表示配套。用 $T_{\alpha\beta}\Omega,\Theta\Omega$ 表点源真空波的谱振幅，则
$$
    \xi_{g,\chi}=\chi(a)\left(
      -\frac{\widehat{g''}(k)}{ab}\,\Theta\Omega
      +\frac{2i\widehat{g'''}(k)}{a^2 b}\,T_{yu}\Omega
                         \right),\qquad 2ab=M^2+k^2 .               \tag{3}
$$
这里只用正 $a,b$ 的部分。式 (3) 的 $a$ 支撑为固定紧带，振幅被
$$
                 C_l(1+|k|)^{-l}(|w(M)|+(1+M)^{-1})
$$
上盖，见单带稿第 1 节，故确为普通向量。它不需要是局域算子作用真空。

## 2　控制旧换窗误差

仍用 $\delta=N^{-8},\ \gamma=1/200,\ s=\delta^{2\gamma}$。写
$$
 G_\delta=-\int\lambda_\delta'(u)e^{iua}H_g e^{-iua}\,du,\qquad
             P_N=\chi(a/N).
$$
先将[曲率稿第 4 节](kktrace.md)的 $O(1)$ 误差做小。因为 $H_g$ 受 $\|g\|_\infty b$ 支配，$a,b$ 强对易，对旧文的 $x_{0,\delta}$ 可在 $b$ 图中展开内侧平移至一次，二阶余量 $O(\delta^2)$。并有
$$
     \|b(x_{0,\delta}-x)\|+\|ba(x_{0,\delta}-x)\|=O(\delta).
$$
此处用高斯磨光中心平移 $O(\delta)$，固定阶平移图至多花推进参数的固定指数矩，截断尾超任意幂小。外侧 $P_N e^{iua}$ 在算子范数中一次 Taylor 余量 $O(N^2\delta^2)$。常数项因 $\int\lambda_\delta'=0$ 消失，故
$$
          P_N G_\delta x_{0,\delta}=P_N K_g x+O(N^2\delta).          \tag{4}
$$

按曲率稿 (3)，右侧要估计的是 $P_N(D_\delta'-A_\delta)$ 作用在四份应力波上。在 $a/N$ 落入 $\operatorname{supp}\chi$ 的固定稍大紧邻域之外，照单带稿处理，误差任意幂小。在邻域内，粗窗及粗端点任意幂小，细端点亦幂小。剩余的两份体积波在此带内范数一致有界。由 $\chi$ 的 Fourier 反演，
$$
       \|[P_N,D_\delta'-A_\delta]\|
         \le C_\chi N^{-1}\|[a,D_\delta'-A_\delta]\|=O(N^{-1}).
$$
可将 $P_N$ 移到这两波上。又 $\|D_\delta'-D'\|+\|A_\delta-A\|=O(\delta)$，因为两份高斯代表分别用实高斯及固定虚平移高斯卷积，扩楔的模推进和反射均是平移共轭，原局域测试具有有界平移导数。故在 (4) 中可改为 $(D'-A)P_N$ 作用于
$$
                 j^*_\delta=
                  \int\theta\rho g''\Theta\Omega
                         -2\int u\theta\rho g'''T_{yu}\Omega,         \tag{5}
$$
误差为幂小。

## 3　撤掉大 boost

将 $U_{-\log N}$ 作用于 $P_N j^*_\delta$。按 $U_r aU_r^*=e^{-r}a,\ U_r bU_r^*=e^r b$，普通乘子中的 $a,b$ 要分别换成 $N a,b/N$，$P_N$ 变成 $\chi(a)$。点源 $\Theta\Omega$ 不变，$T_{yu}\Omega$ 乘 $N$，这是下标 $u$ 与 $\partial_u$ 同权的协变性。积分变量的度量 $db\,dk\,dM/b$ 不变。在 $a\in\operatorname{supp}\chi$ 上有
$$
 \begin{aligned}
     N\widehat\theta(Na)&=i/a+O(N^{-c}),\\
     N^2\widehat{u\theta}(Na)&=-1/a^2+O(N^{-c}),\\
      N^{-1}\widehat\rho(b/N)&=(i/b)\,\widehat{\rho_1'}(sb/N).
 \end{aligned}
$$
这里 $\rho(v)=\rho_1(v/s)$。前两式先将 $\theta'=\lambda_\delta-\lambda_s^-$ 作 Fourier 变换，除以 $-iNa$，再作一次频率导数。$\delta N=N^{-7}$ 而 $sN=N^{1-16\gamma}$，故可取共同正 $c$。第三式在 $b>0$ 使用。将 $\widehat{\rho_1'}$ 换成一的误差不超过 $C_\alpha(sb/N)^\alpha$，其中 $0<\alpha<\min(1/4,\zeta/2)$。因 $b\lesssim M^2+k^2$，乘前述统一振幅后由 (1) 在平方范数上仍有幂小。因此
$$
                    U_{-\log N}P_N j^*_\delta
                            =\xi_{g,\chi}+O(N^{-\epsilon}) .
$$
结合 (4)–(5) 得 (2)。

## 4　可和条件的准确读法

取固定的 $\chi$ 在 $[1,2]$ 上等于一。有限重叠与 (2) 给
$$
    H_g x\in{\rm Dom}\,a
       \quad\Longleftrightarrow\quad
       \sum_{j\ge0}\|(D'-A)U_{j\log2}\xi_{g,\chi}\|^2 <\infty .    \tag{6}
$$
因为 $H_g a x$ 已为普通向量，在 $a\le1$ 上也无需估计高频。因而可和性现在只需对一枚固定波的等间隔 boost 轨道检查，系数的平方由实际两代表给出。并非单纯的真空二点混合条件。即使 $U_{j\log2}\xi$ 弱趋于零，有界算子 $D'-A$ 也未必将它送到强零。

例如对[紧支中线稿](kkcompact.md)的 $f_r,\ 0\le r\le t_0$，若某枚 $x$ 使 (6) 右边在这一族上有统一上盖，则对该 $x$ 的 $K_{f_r}$ 上盖可取普通范数。前稿方程遂给 $\|(Y_n(t)-1)x\|^2+\mathscr D_n(t;x)\le C_x t$。取中线长对数平均便能在该向量上排除全部固定小时间的通道塌缩，前提是 $x\perp\Omega$ 非零。这里没有证明 (6) 的实际右端有限。式 (2) 适用于任意固定紧支剖面，不包含全抛物线，也不是整场伸缩群的构造。

[two]: ../../20261211-ising-c4-02-entropy/audit/disjoint.md
