# 分离横向剖面的有限纵向窗

使用 [c4-08 的增广网与剖面谱](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 和[有界剖面测度](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)，时间坐标仍为 $2du\,dv-dy^2$。仅取该稿的伸缩不变概率。记 $H_f=b G_f$，$f,g$ 是实光滑紧支横向剖面，支撑有正距。用真空波
$$
 T_{yv}=b(Mw-k c_T),\qquad 2ab=M^2+k^2 .
$$
$\Omega$ 上的记法省略真空向量和共同 Fourier 因子。[c4-02 的能量型](../../20261211-ising-c4-02-entropy/metric.md)使 $G_f$ 保持 $\operatorname{Dom}\sqrt{k^2+M^2}$，与 $b$ 对易。故 $E=1+a+b$ 时
$$
        \|\sqrt E\,H_f\psi\|\le C_f\|E^{3/2}\psi\|.                 \tag{1}
$$
取一枚作过紧支光滑小群卷积的有界 Hermitian 算子 $C$，紧含于左楔 $W^{\rm opp}=\{u>0,v<0\}$。令 $\rho\in C_c^\infty((0,\infty))$ 实。这一有限 $v$ 窗不必避开将要配对的右侧向量在 $v$ 上的投影。记
$$
     L_\tau=\int \tau^{-1}\ell(u/\tau)\rho(v)g(y)
                             T_{yv}(u,v,y)\Omega\,du\,dv\,dy ,
$$
$\widehat\ell(a)=\int e^{iau}\ell(u)\,du$ 光滑且支在 $1<a<2$，$0<\tau<1$。

## 结果

取[晚楔逼近 (1)](sector.md) 中 $m=2,L=1,\epsilon=1/8$ 的稠密族 $\mathcal V$。则
$$
       \boxed{\quad
        |\langle L_\tau,C iH_f\psi\rangle|
                        \le C_{\psi,C,f,g,\rho,\ell}\,\tau^{1/8}
                   \qquad (\psi\in\mathcal V).
       \quad}                                                       \tag{2}
$$
这是单个高正法向动量窗的弱估计。它只在稠密输入上成立，与整个半光线阶跃的估计有差距。

## 真空波

有
$$
       \|E^{-1/2}L_\tau\|\le C\tau^{-1/4}.                           \tag{3}
$$
确实用 $dM\,dk\,db/b$，对 $M$ 的有效范围为 $O(\sqrt{b/\tau})$，$a\asymp1/\tau$。偏振振幅乘 $E^{-1/2}$ 后至多 $C b^{3/2}$。对 $b,k$ 用两枚紧支光滑窗的 Fourier 衰减即可。

对任一固定紧支光滑 $\chi$，设 $L_\tau^-$ 把 $\ell(u/\tau)$ 换为 $\mathbf1_{u<0}\chi(u)\ell(u/\tau)$。则
$$
                  \|H_f L_\tau^-\|\le C\tau^{1/4}.                 \tag{4}
$$
不限定法向频率的符号，$\bar\ell$ 也成立。证明用 [剖面谱的二次上盖 (4)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 及[应力投影 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md)。令
$$
       P_\tau(z)=\int_{-\infty}^0 \chi(\tau t)\ell(t)e^{izt}\,dt .
$$
任意整数 $j\ge0$ 有 $|P_\tau^{(j)}(z)|\le C_j(1+|z|)^{-1-j}$，由 $j+1$ 次分部积分，端点只剩最后一项。$L_\tau^-$ 的两枚质量振幅为
$$
        b\,\widehat\rho(b)\widehat g(-k)\,(M,-k)\,
                                P_\tau(\tau(M^2+k^2)/(2b)).
$$
其范数有限，靠 $\int^\infty M^{-2} dM$ 收敛。为使用 $bh$，对 $M^j F(M^2)$ 分别用 Dirichlet 的 $j=1$ 和 Neumann 的 $j=0$，
$$
 h_j(M^j F)= -M^j((4j+2)F'+4M^2F'').
$$
端点满足所需奇偶条件，亦可先作远端平滑截断。乘 $b$ 后这一步多得 $C\tau$，将 $P_\tau$ 换为 $(1+\tau M^2/(2b))^{-1}$ 作上盖已足够。对 $b f(Y)$ 部分，可先在每个 $b,M$ 处减去把 $P_\tau$ 参数中 $k^2$ 去掉的振幅。其横向 Fourier 逆变换支在 $\operatorname{supp}g$，故被 $f$ 消灭。差乘 $b$ 后同样多得 $C\tau(1+k^2)$。综上
$$
 \|H_f L_\tau^-\|^2
  \le C_N\tau^2\int b(1+b+|k|)^{-N}
             (M^2+k^2)(1+\tau M^2/(2b))^{-2}\,db\,dk\,dM
  \le C\tau^{1/2}.
$$
这里先用质量积分的 $(b/\tau)^{3/2}$ 和 $(b/\tau)^{1/2}$。这也证明 (4) 不依赖 $\ell$ 的单侧频率假设。传递到不连续的半窗，可先把半轴截断到 $u<-\eta$ 再光滑，截断过渡宽度取 $\eta$，其 Fourier 上盖对固定 $\tau$ 一致，由同样分部积分得到。然后按上述可积界送 $\eta\downarrow0$。

## 局部交换

选 $V>\max\operatorname{supp}\rho+1$，$l=1$。先对 $A$ 为 $W_{V,l}$ 中具有紧支余量的有界 Hermitian 算子，$A,C$ 均有光滑的真空平移向量。对 $|s|$ 小，令 $A_s=\operatorname{Ad}(e^{isH_f})A$、$C_s$ 同理。由 $H_f$ 对切口的作用及常数平移的上盖，可在 $v$ 方向给两楔各放宽至多 $|s|\|f\|_\infty$，取 $A_s$ 的楔顶 $u=0$。于是 $A_s,C_t$ 在 $s,t$ 足够小时对易。

令 $Z=CA\Omega,Z_A'=C iH_f A\Omega,Z_C'=A iH_f C\Omega$。如 [c4-08 通量 (2)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)，有 $Z_A'+Z_C'=iH_f Z$。令 $\mathcal I(v,w)=\langle v,w\rangle-\langle w,v\rangle$，实测试在 $u$ 上限制到足够小的固定邻域，横向和纵向读数仍为 $g,\rho$。磁场与应力的局部性给
$$
  \mathcal I(T_{yv}\Omega,Z_A')
    =\begin{cases}
      0 & u>0,\\
      \mathcal I(T_{yv}\Omega,iH_f Z) &u<0.
      \end{cases}                                                   \tag{5}
$$
对第一行，$T_{yv}$ 与 $A_s$ 类空，且与 $C$ 类空，因为 $C$ 有固定 $u>0$ 下界。对第二行，同理 $T_{yv}$ 与 $C_s,A$ 类空，故对 $Z_C'$ 的同一实差为零。等式先用于避开 $u=0$ 的实光滑测试，再作半窗。$T_{yv}$ 两个半窗各给有限真空向量，直接对真空向量取极限即可，无需假定某个一阶导数在 $u=0$ 连续。

对复 $A$，(5) 用 Hermitian 实虚部线性延拓。将左侧 $\mathcal I$ 对 $u$ 的测试取 $\tau^{-1}\bar\ell(u/\tau)$。取 $\chi=1$ 在零的邻域、支在上述小邻域内。$1-\chi$ 的部分给 $O_N(\tau^N)$ 乘 $\|b A\Omega\|+\|b A^*\Omega\|$，由 Schwartz 估计及 $H_f$ 的 $b$ 界。由于 $\ell$ 的单侧频率，完整差的第二项恒为零。第一项恰为 $\langle L_\tau,C iH_f A\Omega\rangle$，这里内积对第二变量线性。右侧以 (4) 控制，得到
$$
 |\langle L_\tau,C iH_f A\Omega\rangle|
       \le C\tau^{1/4}(\|A\Omega\|_{(1)}+\|A^*\Omega\|_{(1)}).
                                                                    \tag{6}
$$
常数不含 $\|A\|$。这一步必须同时保留两个图坐标，半窗的第二项一般不为零。

用[晚楔逼近](sector.md)给 $\psi$ 选择 $A_\tau$。$C$ 保持 $\sqrt E$ 域，由时间卷积的有界交换子及插值得出。由 (1)、(3)，替换误差至多 $C\tau^{-1/4}\|\psi-A_\tau\Omega\|_{(2)}$。与 (6) 合用即得 (2)。对一般 $\mathcal H$ 图向量，(3) 中增长的因子仍在，不能据稠密性推出相同估计。

## 纵向长尾

如将 $\rho$ 换为 $\rho_\infty(v/V)$，其中 $\rho_\infty$ 为从零至一的光滑阶跃，导数紧支，$V\ge1$，则 (3) 变成
$$
             \|E^{-1/2} L_{\tau,\mathrm{tail}}\|
                          \le C \tau^{-1/4} V^{-3/4}.                \tag{7}
$$
在 $b>0$ 用 $C_N b^{-1}(1+Vb)^{-N}$ 代替 $\widehat\rho(b)$，(3) 中 $b$ 方向的积分是 $\int_0^\infty b^{1/2}(1+Vb)^{-2N}db$。阶跃按先在无穷处加光滑截断再送去截断取极限，$b=0$ 上不保留点质量。估计 (7) 若单用需要 $V\gg\tau^{-1/3}$。这与[晚楔常数 (2)](sector.md) 尚不相容。
