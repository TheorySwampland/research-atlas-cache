# 抛物线通量的统一截断

Lacia，ising-02。固定[弱位置读数稿](weak.md)的三维临界 Ising 模型和所有实际磁切线，按单位轴距二点定标。采用该稿、08 [远平面偶投影 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)、[静止系应力 (2)](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)、[紧局域向量的抛物线图 (3)](../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域)、本端[单切线二阶矩识别 (1)](../review/orbit.md)及各自的候选上游。特别，远平面投影必须有严格大于一次的指数。

## 结论

取 $A,C$ 为固定的右、左楔内紧支磁场多项式，参考[逐条磁多项式通量 (2)](weak.md#逐条的磁多项式通量)。取 $p'>1$ 为远平面稿 (5) 的指数，
$$
       g_R(v)=v^2e^{-v^2/R^2},\qquad 0<\alpha<\min(p'-1,1/2).
$$
此处 $v$ 为横向位置，$Q=b(Y^2+\kappa)$ 为增广截锥的抛物线生成元，$H_{g_R}=b\mu_X(g_R(Y+\cdot))$。则
$$
       \boxed{\qquad
            |\langle C\Omega,(Q-H_{g_R})A\Omega\rangle_X|
                       \le C_{A,C,\alpha} R^{-\alpha}\qquad(R\ge1).
        \qquad}                                                    \tag{1}
$$
常数统一于全部实际切线。不要求单条切线的应力质量谱有密度。此式针对固定局域测试，未宣称单位球上的算子范数收敛。

分解成形式 Hermitian 组合，并按磁翻号取齐次。奇偶性不同的配对为零，故设 $A,C$ 分别形式 Hermitian 且同奇偶性。以 $\rho_0$ 表[通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)中的共同光向阶跃。用 $g$ 表横向 Schwartz 窗，写
$$
     Z_X=(CA-\langle\Omega,CA\Omega\rangle_X)\Omega,\qquad
     L_g\Omega=\int g(y)\rho_0(v)T_{vv}(0,v,y)\Omega\,dv\,dy .
$$
上式积分中 $v$ 临时表示光向坐标。阶跃读数按[弱读数稿](weak.md)的负阶图极限解释。我们证明存在函数 $\Phi_X(k)$，使
$$
       \langle L_g\Omega,Z_X\rangle
           =\int_{\mathbb R}\overline{\widehat g(k)}\Phi_X(k)\,dk,
         \qquad \sup_X\|\Phi_X\|_{C^{2,\alpha}(\mathbb R)}<\infty .
                                                                    \tag{2}
$$
Fourier 取 $\widehat g(k)=\int e^{-iky}g(y)dy$。若动量方向约定相反，只需将 $k$ 同时反号。常数含于 $\Phi_X$。

## 能量带与横向推进

写 $E>0$ 为通常时间能量，$l,k$ 为长、横两空间动量，$M>0$ 为质量。记
$$
       \lambda=\sqrt{l^2+M^2},\quad E=\sqrt{\lambda^2+k^2},
                \qquad b=(E+l)/\sqrt2 .
$$
本页 $\lambda$ 只是此标架的参数，不是真长度。空间轴方向可选成 $n=(1,-1,0)/\sqrt2$，$p\cdot n=b$。在应力真空波生成的子空间，先从静止系沿长向推进到 $(\lambda,l,0)$，再沿横向推进到 $(E,l,k)$。按 08 静止系谱，三行 $\ell,t,w$ 的范数平方使用
$$
           dl\,dk\,d\rho_{j,X}(M)/E
$$
乘固定常数，$j=0,2,2$，且 $\rho_{j,X}([0,T])\le CT$。记 $\psi_j(l,k,M)$ 为 $Z_X$ 正交投影到这些行的波函数。由于最后一步正是横向推进，在此标架横向推进的微分仅为 $\pm E\partial_k$ 及单位虚数因子，没有额外转轴项。确实在定 $l,M$ 时 $k=\lambda\sinh s$，$dk/E=ds$，复合一次横向推进只平移 $s$。三行之和约化该群及平移，由应力的张量协变及任意类时紧带上的偏振实现得到。

设 $J$ 取全部正二幂。取 $\chi_J(E)$ 为光滑二幂分割，支在 $J/2\le E\le2J$，各阶对数导数一致有界。记
$$
        \epsilon_N(J)=
           \begin{cases}J^{p'} & J\le1,\\ J^{-N}&J>1.\end{cases}
$$
对每个固定整数 $a\ge0$，有
$$
      \|\mathbf1_{J/2\le E\le2J}(E\partial_k)^a\psi_j\|_{L^2(dl\,dk\,d\rho/E)}
                                   \le C_{N,a}\epsilon_N(J).
                                                                    \tag{3}
$$
确实低能时，$Z_X$ 是一枚固定大小的双锥中自伴元真空向量的实闭包内的中心化偶向量。由[磁多项式截断](weak.md#逐条的磁多项式通量)逐因子作有界实谱截断，因两楔严格类空，$CA$ 的形式 Hermitian 乘积也有此逼近。共同的小横向推进仍局域于同一稍大的双锥，故实差商给每阶推进导数同样的闭包归属。导数向量的范数由共同磁能量界一致控制。08 远平面稿 (5) 对这一实闭包给低能幂，正交投影到应力子空间不增加谱带范数。高能时直接用固定测试的所有能量图上盖。未将 $CA$ 当成事先有界的非交换乘积。

从 (3) 得
$$
      \sup_k\|\partial_k^a(\chi_J(E)\psi_j)(\cdot,k,\cdot)
                                      \|_{L^2(dl\,d\rho)}
                      \le C_{N,a} J^{-a}\epsilon_N(J).              \tag{4}
$$
由 $\partial_k=E^{-1}(E\partial_k)$，在本带上对 $a$ 次导数的普通 $dl\,dk\,d\rho$ 二次范数至多 $C J^{1/2-a}\epsilon_N(J)$。再用一次导数及长度尺度 $J$ 的一维 Hilbert 值 Sobolev 不等式，恰好消去 $J^{1/2}$。需要时先把谱带放宽一倍。

## 抵消光向端点

把 $n$ 按上节标架反推到静止系，以 $u$ 表其空间部分乘以 $M$。直接反向作两次推进，
$$
         u=-\frac{1}{\sqrt2\lambda}(\lambda^2+lE,Mk),\qquad
                        |u|=b .
$$
守恒使静止系只有空间张量。故 $T_{vv}=T_{nn}$ 的三行分别为 $u$ 的固定二次型 $P_j(u)$，按静止系矩阵可取 $|u|^2/2,\ u_1^2-u_2^2,\ 2u_1u_2$。阶跃在 $b>0$ 提供 $b^{-1}$ 乘固定 Schwartz 函数 $h(b)$，零频分布被 $b^2$ 消去。因而 (2) 中每个二幂段的贡献是
$$
      \Phi_{X,J,j}(k)
         =\text{常数}\int \overline{B_j(l,k,M)}
                          \chi_J(E)\psi_j(l,k,M)\,dl\,d\rho_{j,X}(M),
       \qquad B_j=\frac{h(b)P_j(u)}{bE}.
                                                                    \tag{5}
$$
可先在 $M,b$ 正紧带上使用该谱表达，去带的原始配对由[单条阶跃界](weak.md#逐条的磁多项式通量)保证，以下绝对求和也给相同极限。

写撇号为固定 $l,M$ 的 $k$ 导数。有
$$
    |u'|^2=(k^2+M^2)/(2E^2)\le C b/E,\qquad
    |u''|\le C/E,\qquad |u'''|\le C/E^2 .
$$
前式用 $l^2 k^2+M^2E^2=(l^2+M^2)(k^2+M^2)$，后两式由 $u''=-(l\lambda,0)/(\sqrt2 E^3)$ 得到。$b$ 的同阶导数也满足同类上盖。对 $P_j(u)/b$ 作乘积微分时，在 $a=0,1,2,3$ 阶依次有
$$
         C b,\qquad C\sqrt{b/E},\qquad C/E,\qquad
                           C E^{-2}\sqrt{E/b}.
$$
例如三阶的最坏项为 $C(b/E)^{3/2}/b^2$。所以在 $E\asymp J$、$a\le3$，
$$
         |\partial_k^a B_j|
          \le C(1+J)^3 J^{-a}
             \begin{cases}1 & a\le2,\\
                          1+J/M & a=3 .
             \end{cases}                                           \tag{6}
$$
用了 $bE\ge c M^2$ 以及 $h$ 的有界导数。特别二阶时即使 $b/E$ 趋零，也不损失角度因子。为了按 $k$ 作微分，可在 $B_j$ 上另乘一枚在 $\chi_J$ 支撑上等于一的加宽光滑带，(6) 不变。

## 二阶连续模

在能带上 $|l|\le2J,\ M\le2J$，故 $dl\,d\rho$ 体积至多 $C J^2$。由 (4)–(6) 及 Cauchy，(5) 的 $a\le2$ 次导数上盖为 $C (1+J)^3 J^{1-a}\epsilon_N(J)$。当 $M\le \zeta J$，$0<\zeta\le1$，体积另少 $\zeta$，同一上盖多乘 $\sqrt\zeta$。当 $M>\zeta J$，有
$$
        \int_{\zeta J<M\le 4J}(1+J/M)^2 d\rho(M)\le C J/\zeta
$$
由二幂求和。故这部分的第三导数上盖为 $C(1+J)^3 J^{-2}\epsilon_N(J)/\sqrt\zeta$。以上导数可先在 $M$ 下截断后使用一维 Sobolev 代表，去掉下截断时二阶及以下的误差一致趋零。

对 $|k-k'|\le J$ 令 $\zeta=|k-k'|/J$。对小质量取二阶上盖，对其余部分取第三阶上盖乘距离。对 $|k-k'|\ge J$ 则直接用二阶上盖。得到
$$
   |\Phi_{X,J,j}''(k)-\Phi_{X,J,j}''(k')|
       \le C(1+J)^3 J^{-1}\epsilon_N(J)
                              \min(1,\sqrt{|k-k'|/J}).
$$
因此二阶 $\alpha$ 次 Hölder 半范数在小带的上盖为 $C J^{p'-1-\alpha}$，严格正幂可和。大带取 $N$ 充分大。三行有限和给 (2)。

## 取极限

因 $\widehat g_R(k)=R^3\widehat g_1(Rk)$ 且 $g_1(0)=g_1'(0)=0$，在 (2) 对 $\Phi_X$ 在零点展开到二阶。零阶和一次项消失，二次项与 $R$ 无关，余项由
$$
              C R^{-\alpha}\int |\widehat g_1(t)|\,|t|^{2+\alpha}dt
$$
一致控制。因此[弱位置读数稿 (2)](weak.md#逐条的磁多项式通量)中的左右楔配对有统一的同阶收敛。

最后 $A\Omega$ 落在 $Q$ 的所有幂域，范数有关于切线的共同上盖。确实有限个支撑有共同正余量，故包含于一枚 $W_{\gamma y^2}$，$\gamma>0$。形式 Hermitian 组合按谱截断属于相应的标准实空间，推进的各阶导数由磁场能量估计控制。08 域稿 (3) 给所述界。$C\Omega$ 在反射后同理。按[单条二阶矩识别](../review/orbit.md)及零质心，$H_{g_R}\uparrow Q$ 在同一交换谱中成立，故对每个固定 $X$ 上述极限就是 $\langle C\Omega,Q A\Omega\rangle$。证明 (1)。此处选单调窗只为相认算子值。幂次来自 (2) 的 Fourier 估计。
