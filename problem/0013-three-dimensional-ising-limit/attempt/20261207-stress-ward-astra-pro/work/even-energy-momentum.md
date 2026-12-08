# 扣除独立磁配对后，中间偶态的能量和二维动量

在原切面上用无量纲中间能量、动量 $(e,v)=(RH,R\boldsymbol P)$。两个磁端态 $\Phi=\Phi_f,\Phi_g=S^{m}\Phi_f$ 及面元上的 $v_x^a=M_x\Phi_a$ 依[锐偶能带 (1)](sharp-even-cut.md)。有限宏观切盘取同文 $w_M(x/R)$。令 $d\mathsf E_R(e,v)$ 是中间偶态能量及两切向格移的联合谱。定义
$$
 d\mu_{R,M}=\gamma\sum_x w_M(x/R)
 [\langle v_x^f,d\mathsf E_R v_{x+q}^g\rangle-
         \langle v_{x+q}^f,d\mathsf E_R v_x^g\rangle] .
$$
允许复谱以同时识别 $v$ 的取向，实际物理读数取实部。点自旋磁谱记 $d\nu(\varepsilon,k)$，下窗谱记 $d\mu_f(E,p)$，这里 $k,p$ 各有两个分量，$k+p$ 回到第一 Brillouin 区。扣除两枚局部自旋彼此配对、两枚外磁源彼此配对的真谱。该项逐面元相同，未乘 $T$ 时为
$$
 db_R=(R(\varepsilon+E),R(k+p))_\#
       [2i\sin k_q\,e^{imp_q}d\nu(\varepsilon,k)d\mu_f(E,p)] .
$$
这个配对是独立的两份原奇态用张量积转移所给的矩，并且对任意只依能量的测试其值都为零（$k_q$ 反射）。乘回物理一步与等时项之差，定义
$$
 dJ^c_{R,M}=R(e^{-e/R}-1)
    [d\mu_{R,M}-\gamma\textstyle\sum_x w_M(x/R)\,db_R].
$$
在能量动量都不限制时，上式恢复物理切盘剪切。$c$ 仅表示已扣去上述一个配对，两个交叉配对仍在其中。[不先扣除此配对的总动量读数](even-momentum-density.md)

写 $a_R=\chi_R/R^3,\ \delta_R=R a_R$。在正 Coulomb 分支令 $G(RX)/a_R\to c_*/|X|$，$\delta_R\to\delta_*$，$m_0=3/2$，以下用该分支的宏观分离四点 Wick 极限。沿该分支，对任一实的 $h\in C_c([0,\infty)\times\mathbb R^2)$，
$$
 \lim_{M\to\infty}\lim_{R\to\infty}\operatorname{Re}\!\int h\,dJ^c_{R,M}
  =4\gamma\delta_*\int h(2|k|,2k)|k|\,k_q\sin(m_0k_q)
                 |A_f(k)|^2\,\frac{d^2k}{(2\pi)^2}.                 \tag{1}
$$
$A_f(k)=2\pi c_*|k|^{-1}\int_0^\infty e^{-u|k|}\widehat f(k,u)du$，距切口深度为 $u$。因此在每个有界宏观能区，完整已扣配对的有向一步读数只落在 $e=|v|$ 上。任意紧支于严格类时区 $e>|v|$ 的连续谱权给绝对 $o(1)$（按上述耗尽次序）。非负且在壳上一片开集严格正的测试，若该片及其余壳上支撑均处于 $0<|v_q|<2\pi/m_0$，则给严格正读数；收在 $2\pi/m_0<|v_q|<4\pi/m_0$ 则给严格负读数。所用可分离非零正窗的 $A_f$ 在这类开集不恒零，见[有号波瓣 (11)](cut-momentum-strip.md)。弱分支上，每个固定切盘内、有界能带的这份测度全变差均为 $O_{M,B}(\delta_R)$，所以 (1) 右边相应为零。

## 带空间平移的热矩

[锐偶能带的变差比较 (5)](sharp-even-cut.md)在每个 $e\le B$ 也用于联合谱的任意分割：$v_{x+q}^a-v_x^a=(S-1)v_x^a+R^{-1}S v_x^{a'}$，低能上的切向一步差范数至多 $CB/R$。分割后用谱正交性及 Cauchy–Schwarz，与只分割能量的常数相同。独立配对用两份原态的张量积；$e\le B$ 强制 $|\sin k_q|\le CB/R$。其绝对质量上盖中的 $\int_{R\varepsilon\le B}d\nu\le C_B a_R$，因为点自旋隔 $R$ 格热矩为 $G(Rn)\le Ca_R$，磁态范数有界。计固定宏观切盘的 $O_M(R^2)$ 个格点后，同样只需 $C_{M,B}\delta_R$。两份测度在 $e$ 各单位段都容许 $C_{s,M}(1+e)^C e^{se}\delta_R$ 的上界，可取任意固定 $s>0$，由先在 $sR$ 深度取相同正热矩得到。两者在固定有界能量上的动量 $v$ 亦由原格谱锥一致有界。这给局部弱紧性并可测试任意 $t>0$ 的热矩。为识别两个动量分量，在热矩中再加切向平移 $j=\lfloor RZ\rfloor$，$Z\in\mathbb R^2$。有界能段上的取整误差趋零，远能尾由热权控制。

令 $b_a(X,t)=\int e^{ikX-t|k|} A_a(k)d^2k/(2\pi)^2$，其中 $A_g(k)=e^{-im_0 k_q}A_f(k)$。这步的 $S^j$ 将右内自旋及上窗一起移 $j$。在固定切盘与 $t>0$，两个内根法向隔 $tR+O(1)$，两外窗各自有原缓冲。分离四点的连通核及其一步格差用[矩形剪切的局部格差 (3)–(4)](rectangle-shear-response.md)，有限 $Z$ 改变紧集，不改变空隙。因此真谱减去独立配对后的 Laplace–Fourier 热矩极限，除了和 $t,Z$ 无关的直接交叉配对外，是
$$
 \gamma\delta_*\int w_M(X)\left[
  \partial_q b_f(X+Z,t)b_g(X-Z,t)
   - b_f(X+Z,t)\partial_q b_g(X-Z,t)\right]d^2X .
$$
直接交叉配对里各磁端接同侧内自旋，两个右端一起平移后其距离不变；这部分谱只在 $(e,v)=(0,0)$，被 $R(e^{-e/R}-1)$ 消去。上式的两个位移符号相反，因为左内自旋接上磁窗，右内自旋接下磁窗。故剩余谱是 $(k,l)\mapsto(|k|+|l|,k-l)$ 的推前，密度因子为 $i(k_q-l_q)A_f(k)A_g(l)$，另乘 $w_M$ 的 Fourier 核及 $\gamma\delta_*$。热矩在每个 $t>0,Z$ 上已确定，由 Laplace–Fourier 唯一性得到局部弱极限。有限能带上物理差乘子一致趋于 $-e$。

令 $M\to\infty$，切盘权的 Fourier 变换在 $k+l$ 上构成近似单位。在 $e$ 的固定紧集上，将 $|k|,|l|<\eta$ 的邻域先个别剔去，乘入能量和切向差后费用为 $O(\eta^2)$，同[锐能窗 (7) 后的红外界](sharp-even-cut.md)。其余紧集用 $h$ 的连续性。代 $l=-k$ 得 $(e,v)=(2|k|,2k)$；$A_g(-k)=e^{im_0 k_q}\overline{A_f(k)}$，取实部即为 (1)。能窗单独看时恢复原来的能带公式。壳外的结论是在原两源和有向和下得到，未给出未扣配对的正谱质量或所有微观偶能的贡献。完整 Ward 仍需要固定宏观能宽之外的有向余量。
