# 双槽实时间转移核验

这是对[固定能带分裂](../metric/hard.md)、[双槽校准](../metric/double.md)、[任意输出](../metric/output.md)的局部审读。采用 [08 实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[逐侧色散](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md)及[本分支的远端延拓](external.md)。没有独立复核这些上游结果的全链。下列核验未发现所查分裂及 Wick 符号的矛盾。

## 频率与边界

取物理变换 $e^{-i k^0 t+i\mathbf k\cdot\mathbf y}$，欧氏时间 $\tau$ 对应 $t=i\tau$，共同输出动量 $p$。固定有界能带后，$F=T_1(t,\mathbf y)T_2(0)\Omega$ 在 $\omega=p^0-E_{\rm int}$，$G=T_2(0)T_1(t,\mathbf y)\Omega$ 在 $\omega=E_{\rm int}$，令 $D=F-G$。在高谱分别有 $F(-is)=e^{s\omega}F$、$G(is)=e^{-s\omega}G$。若 $B>2(B_0+|\Re z|+1)$，则
$$
  i\int_0^\infty e^{s(\omega-z)}ds
                  =\frac1{i(\omega-z)},\qquad
  i\int_0^\infty e^{-s(\omega-z)}ds
                  =-\frac1{i(\omega-z)}
$$
分别适用于这两段高谱。这恰是频率 Cauchy 表示的两个符号。改变 $B$ 只移动有限谱带，故可对每个 $z$ 小邻域取同一截断，重叠处拼合。去掉点支撑 Taylor 项后，在空间距零正距处没有额外等时项。把频率磨光 $e^{-\epsilon g(\omega)}$ 的 $g$ 取成大频率处 $|\omega|$，在其余处光滑。对任意固定 $j$ 和足够大 $N>j+2$，$\partial_\omega^N(\omega^j e^{-\epsilon g})$ 的一次范数是 $O_j(\epsilon)$，因为有界段上对 $\omega^j$ 的该阶导数为零，高频段直接代换 $\epsilon\omega$。故逆变换及任意有限导数在远离零的片区有任意多项式权的 $O(\epsilon)$ 上盖。空间测试避开原点时，$D$ 在一段实时间内为零，足以把磨光半轴投影传到真实半轴投影。

## Wick 散度的两个符号

令 $c_0=-i,\ c_j=1\ (j=1,2)$，$d_\mu(k)=(-k^0,-i\mathbf k)_\mu$。每分量满足 $i d_\mu(k)=c_\mu k^\mu$。两条高谱积分的未扣部分对应欧氏两序的拼合，整体系数 $i c_\mu c_\nu c_\rho c_\sigma$。因此第一散度 $i k^\mu$ 收缩以后对应系数为 $-i c_\nu c_\rho c_\sigma$。低谱 Cauchy 项独立给出
$$
   \frac1{2\pi}\int
     \frac{k^\mu\widehat D_{\mu\nu,\rho\sigma}(\omega,\mathbf k)}
          {\omega-k^0}\zeta_B(\omega)\,d\omega
       =-\frac1{2\pi}\int \widehat D_{0\nu,\rho\sigma}(\omega,\mathbf k)
                                         \zeta_B(\omega)\,d\omega .
$$
守恒在积分前以 $(\omega,\mathbf k)$ 收缩即为零。欧氏第一槽在 $\tau=0$ 的导数跳跃是 $G^E-F^E$，即负的实时间低谱 $D$ 除以 $c_0c_\nu c_\rho c_\sigma$。乘 $-i c_\nu c_\rho c_\sigma$ 后正好给上式。第二散度用 $p-k$，低谱中以 $(p^0-\omega,\mathbf p-\mathbf k)$ 收缩为零，所余是 $\omega-k^0$，因此给相反的正号。欧氏坐标 $(x,y)=(x_1-x_2,x_2)$ 中第二导数为 $\partial_y-\partial_x$，跳跃也反号。

两槽交换如先固定第一通道的 $\zeta_B(\omega)$，则反向应取 $\zeta_B(p^0-\omega')$。这时跳跃及分母同时反号，低谱 Cauchy 项一致。高谱积分先在 $|x|>\epsilon$ 比较，$\chi$ 可取中心反演偶；交换 $x\mapsto-x$ 及共同坐标 $y\mapsto y+x$ 后，未扣项一致，所余为同一 Taylor 延拓的局部差。两种截断不完全相同只差有限带，按上一节不改分裂。

## 有界输出向量与对角项

在固定早面时间 $-1$ 取 $F=\overline{e^D\psi}$ 的面读数，此处 $D$ 恢复指时间能量。若 $\psi$ 在能带 $[0,B_0]$，则 $E|F|\le e^{B_0}\|\psi\|$。式 [外端 (8)](external.md) 在整个单位球上一致。近点差距 $r$ 的窗口覆盖固定体积需 $O(r^{-3})$ 项，故近点差变量上的余阶严格小于二。联合测试可先用固定有限半范数的 Fourier 张量展开。两种允许延拓之差为零阶和一阶点接触，各系数允许最初仍为共同位置变量的分布。对称张量一次多项式若第一槽横向，则常数直接为零，一次系数 $A_{abc}$ 满足 $A_{abc}=A_{bac}$ 和 $A_{abc}=-A_{cba}$，轮换得到 $A_{abc}=-A_{abc}$。故第一散度唯一确定该差，且由固定线性运算给出。分离核及其指定散度在共同位移变量中已知能带，因而不需先假定未知接触分布能带受控。存在性来自欧氏几何延拓，第二槽散度和交换相容性由同一延拓给出。

上述核验对每一固定能带进行，未给出将 $B_0\to\infty$ 时仍一致的能量常数。[去磨光稿](hard.md)只在固定正质量和紧推进区域使用。对任意不变概率上的直积分，需始终逐纤维扣真空项。
