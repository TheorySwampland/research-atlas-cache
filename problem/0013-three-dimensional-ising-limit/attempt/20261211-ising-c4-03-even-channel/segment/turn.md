# 反向零旋转余项的单壳和剪切导数

本端 ising-03，Lacia。2026-12-12 UTC。用 07 [反向零旋转 (4)–(6)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转)、[高频自旋 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/carrier.md#扣除法向速度)，02 [带权的旋转导数 (1)、(4)–(5)](../../20261211-ising-c4-02-entropy/audit/mixed.md)、[两枚有界代表 (4)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)，08 [局部流 (5)](../../20261211-ising-c4-08-even-spectrum/normal/local.md#小尺度的局部流)、[反向轴 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/normal/axis.md#小横窗上的一阶估计)、[两次分部 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md#两次法向分部)、[移频壳 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)的候选输入。保留 08 实际切线单位轨道窗和适用扇区。以下 07、02 用到的旋转和流估计只用 08 反向轴所列的有限窗版本，特别不在单截面上使用质量谱有密度。

## 结论

令 $x=A_0\Omega=D'\Omega$ 为原点推进 Gaussian 测试，先取右楔，$R_x=D'-A_0$。$a,b,-k$ 为三份平移生成元，$H_f=b G_f$ 读完整位置，$N$ 为保持 $v$ 的零旋转。令
$$
 l_f(y)=yf(y)-2\int_{-\infty}^y f(z)dz,\qquad
 T_f=[N,H_f]-[a,H_{l_f}] .
$$
这份 $T_f$ 是 07 高频自旋稿的 $R_f$，此页用 $T_{\mu\nu}$ 表应力。$T_f x$ 先按分布读，低能带用带权估计定义。取
$$
             f(y)=\psi(p(y-c)),\quad p\ge2,\qquad c\in J ,
$$
其中 $J$ 为固定紧区间。先取 $\psi$ 光滑紧支，随后也可取 Schwartz。给定固定正紧 $b$ 带 $I$，有
$$
 \boxed{\quad
    \|\mathbf1_I(b)\mathbf1_{\{A\le a\le2A\}}T_f x\|
                    \le C_{x,I,J,\psi}\,p\qquad(1\le A\le p^6).
       \quad}                                                        \tag{1}
$$
常数在 $\psi$ 的 Schwartz 有界集上一致。对 $p^2\ll A\le p^6$，07 原上盖为 $O(A^{1/4}p^{1/2})$。下文给出 (1) 中 $p^2\le A\le p^6$ 时的主项。它只读两份剪切，不读标量迹。

在保持 $v$ 的适配轴，真空应力的三列以 $a,k,M$ 作变量，$N=ia\partial_k$，$b=(M^2+k^2)/(2a)$。用
$$
            Q(M,k)=\frac{M^2 U+Mk V+k^2 W}{M^2+k^2}
$$
表示 $T_{yy}/(2ab)$ 的三列，约定如[剪切稿 (4)](shear.md#纯剪切的差)。固定 $\chi\in C_c^\infty(0,\infty)$，对 $p^2\le A\le p^6$ 令 $w_A$ 的系数为
$$
         \chi(a/A)\,\widehat{f''}(k)\,\partial_k Q(M,k),
         \qquad \widehat f(k)=\int e^{-iky}f(y)dy .
$$
则对某个固定非零常数 $c_*$，有
$$
 \boxed{\quad
  \|\mathbf1_I(b)\big\{\chi(a/A)T_f x-c_* R_x w_A\big\}\|
                  \le C_{x,I,J,\chi,\psi}\,p^{1/2}.
       \quad}                                                        \tag{2}
$$
也允许把 $I$ 换成 $b\le D$。左楔测试把 $R_x$ 的符号互换。允许有限复张成。所有真空波都按相应有限中心窗里的真实标签读，以 $da\,dk\,dM/a$ 作共同二次上盖，见 02 [有限窗 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)。因
$$
         |\partial_k Q|\le \frac{C M}{M^2+k^2},\qquad
         \|w_A\|^2\lesssim_\chi
                  \int |k|^3|\widehat f(k)|^2dk\lesssim_\psi p^2 ,
$$
(2) 给出 (1) 的高壳。$a\le 2p^2$ 的整段由 07 高频自旋稿 (2) 取 $v=p$ 给出。

## 纵向半片代表

先写出从 07 带权证明所需的形式，$f$ 暂取紧支。记 $\|\cdot\|_{-b}=\|(1+b)^{-1}\cdot\|$。在适配轴中以 $P(M,k)$ 表 $T_{vv}/b^2$ 的标签。它一致有界，由静止系 $v$ 向量投影的长度即知。定义广义真空波
$$
                       j(f)=\widehat{f'}(k)P(M,k).
$$
这里和下文把同一 Fourier 归一放入固定常数。对 $T\ge1$，
$$
       \|\mathbf1_{a\le T}j(f)\|_{-b}\le C T^{1/4}\|f'\|_2 .
$$
按 $db\,dM\,dk/b$ 计量，$M\le\sqrt{2bT}$，即得。记
$$
    C(f)=\|f\|_\infty+\|f'\|_2+\|yf\|_2+
             \|l_f'\|_2+\|l_f\|_\infty .
$$
原证明还给
$$
    T_f x=c_0 R_x j(f)+e_f,\qquad
                  \|e_f\|_{-b}\le C_x C(f) .                         \tag{3}
$$
右侧第一项在 $(1+a)^{-1/2}(1+b)^{-1}$ 权下理解。

具体用积分一法窗、宽度 $\epsilon$，及纵截断 $1/\epsilon$。取 07 旋转式 (5) 于同一局部流。$K^{\rm loc}_{l_f}$ 恢复成 $i[a,H_{l_f}]$ 的法向平均，误差由旋转式 (4) 及扩楔回原点的估计至多 $C_x(\|l_f'\|_2+\|l_f\|_\infty)$。纵向远端的 $T_{uv}$ 片付 $C_x\|yf\|_2$。剩下乘 $v f'$ 的 $T_{vv}$ 项按两枚代表交换，每片纵系数乘 $b^2$ 后有统一上盖，在固定 $b>0$ 分别趋于相反的非零常数。确实对 $v\theta(v/\epsilon)\zeta(\epsilon v)$ 两次分部，近零的二阶导数积分为一，远端项的 Fourier 变换趋零。于是两片真空波按上述双权趋于相反的 $j(f)$ 倍数。支配收敛只用
$$
      \int_0^\infty \frac{db}{\sqrt b(1+b)^2}
            \int_0^\infty\frac{dz}{1+z^2/2}<\infty,\qquad M=\sqrt b\,z .
$$
权穿过两代表的界来自一次及混合平移交换子。也可先对紧能测试取分布极限。左侧局部流作用于 $x,Nx$ 的强收敛给所需 $[N,H_f]$，这里把 $N$ 留在测试槽，不对强误差求导。其余有界误差取弱极限即得 (3)。同一论证对 $l_f'$ 紧支而 $l_f$ 有常数尾仍有效，按 02 带权旋转稿的有界原函数段处理。

需要比较 (3) 与**另一枚**法窗。取 $\lambda=\rho_0''$，$\rho_0$ 为积分一的紧支 Gevrey 窗，支撑充分小，使 $\widehat\lambda(\alpha)=-\alpha^2\widehat{\rho_0}(\alpha)$ 在 $\chi$ 的支撑上离零。法向 Fourier 用正相位。置
$$
 \delta=A^{-1},\quad
 F_\delta(f)=\int\lambda_\delta(u)\zeta(\delta v) f(y)T_{vv}\,du\,dv\,dy ,
 \qquad
 m_A(a)=\frac{\chi(a/A)}{\widehat\lambda(a/A)}
$$
并离开所需紧区补零。对 $A\ge p^2$，有
$$
 \begin{split}
  \mathbf1_I\chi(a/A)T_f x
     =\mathbf1_I m_A(a)
      \big\{[N,F_\delta(f)]x
                      -a\widehat\lambda(\delta a) H_{l_f}x\big\}
                                 +O_{x,I,\chi,\psi,J}(\sqrt p).
 \end{split}                                                         \tag{4}
$$
证明按 07 旋转式 (5) 展开右侧。该式局部 $K$ 项先恢复成法向平均，再用 $\|H_{l_f}(e^{-iua}-1)x\|\le |u|\|l_f\|_\infty\|ba x\|$，所减项恰消去，误差及远端项至多 $C_x C(f)=O(\sqrt p)$。带 $v f'$ 的项则为 $c_0 R_x\widehat\lambda(\delta a)j(f)$ 加下列误差。

* 纵向半片导数傅里叶系数与常数之差至多 $C\min(1,\delta b)+C_n(1+b/\delta)^{-n}$。在 $\|\cdot\|_{-b}$ 中，平方上盖除去 $\|f'\|_2^2$ 后至多
  $$
      C A^{1/2}\int_0^\infty
        \frac{\min(1,\delta b)^2+(1+b/\delta)^{-4}}
                     {\sqrt b(1+b)^2}\,db\le C .
  $$
  此处用 $\widehat\lambda$ 迅降先积 $M$。两代表在该权中一致有界。
* 用扩楔代表回原点时，其差在该权中的代价为 $O_x(\delta)$，包括一次 $b$ 平移导数的差。作用在原真空波至多再付 $C A^{1/4}\|f'\|_2$。原点 $x$ 的展开亦然，见 08 局部流 (5) 的 Taylor 步骤。任意固定阶预备余项用应力涂抹的多项式代价支付。
* 把 $m_A$ 或 $\chi(a/A)$ 穿过 $R_x$，在 $\|\cdot\|_{-b}$ 下支付 $O_x(A^{-1})$，由 Fourier 及 $[a,R_x]$ 的带权界。遇到 (3) 中未截带的 $j(f)$，先取 $a\lesssim A$，再对 $a\asymp T\gg A$ 用隔带界 $O_x(T^{-1})$。后者由 $a$ 的谱隙指数积分和同一带权交换子给出。总费用 $O_x(A^{-3/4}\|f'\|_2)$。

故 (3) 所读的主项和右侧一致，得 (4)。这一步特意以纵向半片比较两种法向宽度，免去对 $N$ 求强误差的导数。

## 对同一局部流用两次分部

先要求 $\int f=0$，则 $l_f$ 也紧支。按 08 两次分部式 (2)，把 $F_\delta(f)$ 精确改为
$$
 \delta^2\int\left(
   (\rho_0)_\delta\,\zeta(\delta v) f''T_{yy}
  -(\rho_0)_\delta\,\delta\zeta'(\delta v) f'T_{yu}
  -(\rho_0)'_\delta\,\delta\zeta'(\delta v) f T_{uv}\right)du\,dv\,dy .
$$
在这个等式两边作 $[N,\cdot]$。$N$ 保持 $v$，故与正负半片的阶跃分割相容。正片作用于 $x$ 时，展开后的交换子按局部从属通过 $D'_\delta$，负片通过扩楔的原测试及其推进截尾。这样真空上的交换子直接为 $N$ 作用在相应真空波上。此处没有先在 $x$ 上作普通范数近似再求导。为说明支持问题，$N$ 的无穷小群微分只多涂抹导数、坐标乘法和指标替换，仍紧支于原片，因而 02 两枚代表 (13a) 的交换及 08 返回原点的 Taylor 步骤适用。

记 $j_\delta^+(f)$ 为上式第一项正片真空波，含 $\delta^2$。系数为
$$
   2\delta^2 a\,\widehat{\rho_0}(\delta a)
                 \widehat{f''}(k) m_\delta(b) Q(M,k),
    \qquad
    m_\delta(b)=b\int e^{ibv}\theta(v/\delta)\zeta(\delta v)dv .        \tag{5}
$$
在 (4) 内可以作如下两份替换，
$$
 \begin{aligned}
         [N,F_\delta(f)]x &\rightsquigarrow R_x N j_\delta^+(f),\\
       a\widehat\lambda(\delta a)H_{l_f}x
                       &\rightsquigarrow R_x a j_\delta^+(l_f) .
 \end{aligned}                                                       \tag{6}
$$
总误差在 $\mathbf1_I m_A$ 后至多 $C\sqrt p$。以下详述误差所用上盖，常数可依赖固定的窗和测试。

* 对 $H_{l_f}$ 先按 08 局部流 (5) 恢复为 $F_\delta(l_f)$。误差乘 $a$ 的目标壳后至多 $C(\|l_f\|_2+\|l_f\|_\infty)$。$a$ 通过 $R_x$ 时多出 $[a,R_x] j_\delta^+(l_f)$，其范数至多 $C\delta^{1/2}\|l_f''\|_2$，用 08 两次分部 (4) 第二行。
* 纵向两个远端及第一项不分片的波，在 $N$ 微分后仍至多付 $C(\|f\|_2+\|yf\|_2)$，在另一式中乘 $a$ 后付 $C\|l_f\|_2$。具体令 $B=b/\delta$、$\alpha=\delta a$，有 $|k|,M\le\sqrt{2\alpha B}$。在真空中 $T_{yy},T_{yu},T_{uv}$ 各为二次多项式，单项上盖分别是 $C\alpha B,C\delta^{-1}\alpha\sqrt{\alpha B},C\alpha B$。按 $a,k,M$ 微分，$N$ 给 $ia\partial_k$，可只对多项式求导，不需微分 $Q$ 的商。更具体地，适配轴上 $u$ 的静止投影为 $(a/M)e_z'$，$y$ 的为 $e_i'-(k/M)e_z'$，$v$ 的由动量方向投影为零解出，$T_{uv}$ 系数由 $M^2,Mk,k^2$ 的固定组合给出。纵窗系数对 $k$ 求导只多 $k/\alpha$，乘 $a$ 后为 $k/\delta$。$f',f''$ 在 Fourier 侧用 $k,k^2$，其导数同理。带入前面的 $\delta^2$ 后，三项系数都受 $C_n(1+\alpha+B)^{-n}(|\widehat f|+|\widehat{yf}|)$ 控制，$a$ 项相同。按 $dB\,dk\,dM/B$ 积分，$M$ 给 $O(\sqrt B)$，横向用 Plancherel。这也说明为何纵向远端不必支付 $\|f''\|_2$。
* 对 (5) 的微分及 $a j_\delta^+(l_f)$，未加权范数均至多
  $$
       C A^{1/2}\|y f''\|_2+
               C\||k|^{3/2}\widehat f\|_2 .
  $$
  第一项用 $\int |m_\delta(b)|^2dM\lesssim\sqrt{a/\delta}$ 及 $\widehat{\rho_0}$ 迅降，第二项用 $|b m_\delta'(b)|\le C$ 及
  $|\partial_k(m_\delta Q)|\le C(M^2+k^2)^{-1/2}$。$l_f''=yf''$。扩楔代表的 $O_x(\delta)$ 差、Taylor 中各阶补正项都至多付这份上盖乘 $\delta$，为 $O(\sqrt p)$。各次局部交换的快速误差与 Taylor 余项只需固定阶涂抹导数的多项式上盖。这样证明 (6)。

在 (5) 作用 $N$ 时，$\partial_k\widehat{f''}$ 的项正好与第二份替换抵消。还剩
$$
       2i(\delta a)^2 \widehat{\rho_0}(\delta a)
                      \widehat{f''}(k)\partial_k(m_\delta Q).
$$
把 $m_A$ 通过 $R_x$ 支付 $O(p/A)$，于是只须在 $a\asymp A$ 内计算。在 $\|\cdot\|_{-b}$ 权下，$m_\delta$ 可换成常数 $c_\theta\ne0$，其导数项一并去掉，费用 $O(1)$。事实上一次纵向分部给
$$
 |m_\delta-c_\theta|+|b m_\delta'(b)|
         \le C\min(1,\delta b)+C_n(1+b/\delta)^{-n} .
$$
第一项除以 $1+b$ 后至多 $C/A$，费用至多 $Cp/A$。第二项在本壳有 $b/\delta\asymp M^2+k^2$，故费用至多 $C\|f\|_2$，用 $k^2(M^2+k^2)^{-1/2}$ 在迅降内吸收。注意 $R_x$ 在该权中有界。由 $m_A\widehat\lambda(\delta a)=\chi(a/A)$ 得 (2)，常数由两次分部及 $c_\theta$ 给出。

## 横窗尾部

这里说明本页选用的 $A\le p^6$。对 Schwartz 的 $\psi$，先将 $f$ 用固定光滑窗截在 $|y-c|\le 2$，窗在 $|y-c|\le 1$ 为一。截尾按任意固定阶 Schwartz 半范数付 $O_n(p^{-n})$，可任取 $n$。用 (3) 及 $a\le 2A$ 的上盖（大 $a$ 漏项用隔带和）支付，$A$ 至多 $p^6$，故损失仍任意幂小。(3) 在非紧尾部用更大紧截断取极限即可，常数式 $C(f)$ 不含额外支撑半径，$H_{l_f}$ 亦按 $b$ 上盖强收敛。截后的 $f$ 若积分不为零，减去一枚固定积分一的光滑紧窗乘该积分，幅度 $O(p^{-1})$。这份校正用 (3) 在 $A$ 壳上至多付 $C(1+A^{1/4})/p\le C\sqrt p$，$w_A$ 则只付 $C/p$。余下 $l_f$ 支撑在固定紧区间，$\|l_f\|_\infty+\|l_f\|_2\lesssim1$。上文证明遂适用。$0<a\le2p^2$ 的整段也可直接用 (3) 及相同的隔带求和。

**范围。** 低端可以取完整 $a\le2p^2$，上端只在 $A\le p^6$ 使用 (1)–(2)。上限来自去均值的简便处理。未由此证明 $T_f x$ 在未加权 Hilbert 空间，仍需对高壳求和。
