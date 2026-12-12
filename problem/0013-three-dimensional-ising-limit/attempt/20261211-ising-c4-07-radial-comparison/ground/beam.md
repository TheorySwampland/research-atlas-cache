# 径向热流在临界水平动量的长度热核

本端 ising-c4-07，Lacia。采用[径向正输运 (1)–(5)](transport.md)、[单轴强极限 (4)](channel-limit.md)、[角平均 (2)–(4)](critical.md)、05 [稠密磁波 (4)](../../20261211-ising-c4-05/energy/packet.md)及各自候选前提。固定一条实际切线 $Y$，所有算子在该条真面二次空间。$\Lambda$ 为光面内部长度，$I:L^2(d\rho)\to\mathcal K$ 为实际单磁质量的等距嵌入。沿用前稿磁质量规范 $K(u)=(2\pi/u)\int e^{-u m}\,d\rho(m)$。

用 $p=|\mathbf P|$、$P=P_1$、$a,b,k$ 如单轴稿，$A=(a+b)/\sqrt2$，$P=(b-a)/\sqrt2$，$2ab=M^2+k^2$，$U_\epsilon=e^{i\log(1/\epsilon)J}$。在同一页令
$$
  R_t^h=e^{p/h} e^{-t(A/h+hQ)} e^{-p/h},\qquad
  T_t^h=e^{P/h} e^{-t(A/h+hQ)} e^{-P/h},
                   \qquad 0<h\le1 .
$$
二者都是收缩，前者保持水平转动不变性。

## 结论

取任意**径向磁波**
$$
    F=\mathcal I f=(2\pi p)^{-1/2}f(c,m)\,\xi(0),
              \qquad c=\sqrt{p^2+m^2}+p,\qquad
    \int_{c>m}|f(c,m)|^2\,d\rho(m)\frac{dc}c<\infty .
$$
置 $f_b(m)=\mathbf1_{m<b} f(b,m)$，在 $b\le m$ 定为零。记 $t_h=\frac12\log(2/h)$。对 $0\le\chi\in C_c([0,\infty))$，
$$
 \boxed{\quad
     \lim_{h\downarrow0}
      \langle R_{t_h}^h F,\chi(hp)R_{t_h}^h F\rangle
        =\int_0^\infty \chi(b)
                    \|e^{-b\Lambda^2/2}I f_b\|^2\,\frac{db}{b}.
       \quad}                                                       \tag{1}
$$
亦有下面 (4) 的向量式。特别这里不将预解式或逐谱片的有号弱极限直接换成平方范数极限。所用的是正时间热流的强收敛。$h p$ 所读的有限正动量，在 $X=Y_{[1/h]}$ 自身的单位是 $h^{-2}$ 量级。

## 单轴倾斜后的等距映射

对 $x>0$ 置 $\epsilon=h/(\sqrt2 x)$，$p_\epsilon=U_\epsilon p U_\epsilon^*$。令
$$
 \begin{gathered}
      \mathcal J_{h,x}=h^{-1/2} U_\epsilon e^{-(p-P)/h},\qquad
      \alpha_h(u)=h e^{2u/h^2}/I_0(2u/h^2),\\
      \mathcal K_{h,x}=\sqrt{\alpha_h(hp_\epsilon)}\,\mathcal J_{h,x}.
 \end{gathered}
$$
$I_0$ 为零阶第一类修正 Bessel 函数。则 $\mathcal K_{h,x}$ 在全部径向二次空间上等距。确实径向向量的动量谱测度在给定 $p$ 后角均匀，$e^{-2(p-P)/h}$ 的角均值是 $e^{-2p/h} I_0(2p/h)$，直接相消。取通常的谱截断即可处理 $\alpha_h$ 无界。并且
$$
    \alpha_h(u)\longrightarrow 2\sqrt{\pi u}
             \quad\text{在每个 }[0,L]\text{ 一致}.
$$
由[角平均证明](critical.md#径向分量的精确主项)，在 $u\ge h^2$ 比值误差为 $O(h^2/u)$，在 $u\le h^2$ 两边均为 $O(h)$。

对 $0<x\le y$，
$$
   \mathcal J_{h,y} R_{\frac12\log(y/x)}^h
     =\big[U_{\epsilon_h(y)} T_{\frac12\log(y/x)}^h
                          U_{\epsilon_h(x)}^*\big]\mathcal J_{h,x}.
                                                                    \tag{2}
$$
因为 $e^{-(p-P)/h} R_t^h=T_t^h e^{-(p-P)/h}$，在有界水平谱带输入直接成立，按两边连续性扩展。方括号按[单轴闭端 (4)](channel-limit.md#从任一固定正时刻出发)强趋
$\exp[-(y-x)b(-\partial_k^2+\Lambda^2)/2]$。另有 $h p_{\epsilon_h(y)}\to y b$ 逐谱点，所用三个变量为 $(a,b,k)$。

## 有限正 $x$ 起步

对 $g\in C_c^\infty(0,\infty)$、固定光滑快降质量窗 $d=d(m^2)$，置
$$
       \psi_R=(2\pi p)^{-1/2} g(p/R)d(m^2)\,\xi(0),\qquad
       \gamma_r(k)=(2\pi r)^{-1/2}e^{-k^2/(2r)} .
$$
则在 $db\,dk/b$ 的内部向量表示中，
$$
       \mathcal J_{h,x}\psi_{x/h}
                   \longrightarrow
                     \gamma_{xb}(k)\,g(b)\,I d
                \qquad\text{强收敛}.
$$
先在原磁谱上核对。$U_\epsilon$ 给 $P_\epsilon=(b/\epsilon-\epsilon a)/\sqrt2$，$p_\epsilon=(P_\epsilon^2+k^2)^{1/2}$，$a=(m^2+k^2)/(2b)$。因此 $h p_\epsilon\to xb$，
$(p_\epsilon-P_\epsilon)/h\to k^2/(2xb)$。这给出逐点极限，有界 $b,k,m$ 紧段且 $b$ 离零时可直接传递。范数平方由原水平角平均算出，
$$
   \int |g(hp/x)d(m^2)|^2
               \frac{1}{\alpha_h(hp)}
                     \frac{dp}{\sqrt{p^2+m^2}}d\rho(m)
       \longrightarrow
   \int |g(b)|^2\|I d\|^2
                \frac1{2\sqrt{\pi xb}}\frac{db}b.
$$
这是极限范数平方，因 $\|\gamma_r\|_{L^2(dk)}^2=1/(2\sqrt{\pi r})$。故得强收敛。将此式代入 (2)，横动量的热核只把 $\gamma_{xb}$ 送至 $\gamma_{yb}$，于是
$$
 \boxed{\quad
     \mathcal J_{h,y}R_{\frac12\log(y/x)}^h\psi_{x/h}
          \longrightarrow
          \gamma_{yb}(k)g(b)e^{-(y-x)b\Lambda^2/2} I d
                       \qquad\text{强收敛}.
       \quad}                                                       \tag{3}
$$
在两边分别乘 $\chi(hp_{\epsilon_h(y)})\sqrt{\alpha_h(hp_{\epsilon_h(y)})}$ 和 $\chi(yb)\sqrt{2\sqrt{\pi yb}}$ 仍强收敛，因为所用乘子一致有界且强收敛。这样左侧转为 $\chi(hp_{\epsilon_h(y)})\mathcal K_{h,y}$ 乘原输入，不再有 $h^{-1/2}$ 的算子范数代价。

## 从固定磁波出发

记 $\widetilde\gamma_b=\sqrt{2\sqrt{\pi b}}\,\gamma_b$，故每个 $b$ 上归一。主张对任意连续紧支乘子 $\chi$，
$$
  \boxed{\qquad
      \chi(hp_{\epsilon_h(1)})\mathcal K_{h,1}R_{t_h}^h F
          \longrightarrow
         \chi(b)\widetilde\gamma_b(k)e^{-b\Lambda^2/2} I f_b
                      \quad\text{于二次空间}.
       \qquad}                                                      \tag{4}
$$
两边对 $f$ 的算子范数都不超过 $\|\chi\|_\infty$，由等距和收缩。先用[正输运 (3)](transport.md#固定时间的等距右移)所取的稠密测试。取 $R_0\gg1$ 大而固定，$t_0=\frac12\log(2R_0)$。则
$$
       R_{t_0}^h F
            \longrightarrow (2\pi p)^{-1/2} f_{c/(2R_0)}(m)\xi(0)
                              \qquad(h\downarrow0).
$$
在 $L^2(db\,d\rho/b)$ 中，以有限个 $g_j(b)d_j(m^2)$ 的和逼近 $f_b(m)$，代价 $\delta$，其中 $g_j$ 光滑紧支于正半轴，$d_j$ 用正输运稿 (4) 所允许的 05 [稠密质量窗 (4)](../../20261211-ising-c4-05/energy/packet.md)的线性张成。可对当前固定 $f$ 先取近似，再取 $R_0$。按 $c$ 的等距表示，若将 $g_j$ 的变量取 $c/(2R_0)$，同一误差至多 $\delta$，因为在 $c>m$ 上用 $b=c/(2R_0)$ 换元。改用 $p/R_0$ 时额外代价随 $R_0\to\infty$ 消失。对每个固定 $m$ 在 $p=R_0 z$ 处用 $c/(2R_0)\to z$，两种包络在 $dp/\sqrt{p^2+m^2}$ 下的平方积分各有不依赖 $m,R_0$ 的上盖，故可用质量窗二次可积传递。

再取 $0<x<1$，$h$ 足够小使 $R_0<x/h$。由[无界时长 (4)](transport.md#一段长度无界的平移)，在第二段时长 $\frac12\log(x/(hR_0))$ 之后，各近似分量可替成 $\psi_{x/h}^{(j)}$，代价至多 $C_j(\sqrt x+R_0^{-2})$。最后一段时长 $\frac12\log(1/x)$ 正好用 (3) 及其归一化结论，$y=1$。三段合计为 $t_h$。由归一算子有界，早先的误差只乘 $\|\chi\|_\infty$。先送 $h\downarrow0$，再送 $R_0\to\infty$ 和 $x\downarrow0$。末段极限中的 $e^{-(1-x)b\Lambda^2/2}$ 按支配收敛变为 $e^{-b\Lambda^2/2}$。最后送有限和误差 $\delta\downarrow0$，得 (4)。将 $\chi$ 换成非负窗的平方根，两边取范数即证 (1)。

上述证明只用单轴输运在固定推进坐标中的强极限，未使用实时间导子相乘或把 $G_t$ 与物理磁谱的投影交换。(4) 的输出一般有真实磁谱以外的内部成分。此处还未对来自无穷远磁源的 $h$ 依赖初值作恢复，也未在 (1) 中移除高动量截断。
