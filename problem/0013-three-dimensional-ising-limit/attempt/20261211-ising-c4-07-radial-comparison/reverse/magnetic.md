# 单磁零向式的反序软带

Lacia，ising-c4-07。核对 [02 单磁输入 (2)](../../20261211-ising-c4-02-entropy/front/magnetic.md)，仅取[同一条磁切线](../../20261211-conformal-locality/light/scalar.md)和该稿约定。这里只复核零向软谱与代数，不另审 (1) 的无减项分裂。$\phi$ 为实时间磁场，$T$ 为实时间应力，$\Theta$ 为 Lorentz 迹，$P=(H,\mathbf P)$ 为能动量，$1/2<\alpha\le\beta<3/4$ 为磁幂界。以下均按所引上游候选条件使用。

## 固定正虚度的读数

取 $k=\lambda n+q e$，$p=a n+b\bar n+v e$，$D_0=2b\lambda$，$z_0=D_0-M^2$，$p^2=M^2>0$。输出在固定严格未来类时紧片，$\lambda,z_0$ 均在正紧段。以 $\lambda$ 与零方向的角度共同作光滑紧测试，允许依赖输出的光滑权。在这些条件下[软谱 (3)](../metric/soft.md#唯一可能奇异的谱项)的近极点项只有
$$
                  \phi(0)T_{\mu\nu}(K_m)\Omega,\qquad
        K_m=(E_m,\mathbf k),\quad E_m=\sqrt{|\mathbf k|^2+m^2}.
$$
确实另一序需要 $p-k$ 未来，与 $z_0>0$ 有固定间隙。改为实验室系固定 $\mathbf k$，因为
$$
        k^0=\lambda/\sqrt2,\qquad
     \mathbf k=(\lambda/\sqrt2)(\cos t,\sin t)+q(-\sin t,\cos t),
     \qquad d^2\mathbf k=(\lambda/2)\,d\lambda\,dt .
$$
相应逆变换及有限阶导数在所取紧片上一致光滑。先固定 $\mathbf k$ 是为了不对质量谱及其偏振标签求导。取 $e^0=0$ 的横轴，沿 $\mathbf k$ 和垂直方向的静止标架上 $m e$ 的两个空间分量为 $E_m q/|\mathbf k|$ 和 $m k^0/|\mathbf k|$，允许第二个分量改变固定号。任一 $m\bar n$ 分量一致有界。Cauchy 分母倒数为 $(E_m+k^0)/(m^2+q^2)$。故横横分量的商与 $q=0$ 的差、迹的商与 $q=0$ 的差、以及 $q$ 乘横纵分量的商均由
$$
                          C\min(1,|q|/m)
$$
上盖。按[单条质量谱](../orbit/fiber.md#质量波的图范数) $\rho_i([0,m])\le Cm$ 分二幂段，取平方积分只付 $O(|q|)$。固定 $\mathbf k$ 的标签对 $q$ 不变，左乘的 $\phi(0)$ 在两份固定能带间有[点型界 (2)](../../20261211-conformal-locality/shellflux/point.md)。故这三项误差在测试后为 $O(\sqrt{|q|})$ 的向量。依赖 $p$ 的系数先用固定盒的 Fourier 级数分开。远频项及紧支分裂差按光滑参数收敛。这不要求在单条实射线上直接限制任意输出波。

代数上，以 $z=z_0-2vq+q^2$ 代入该稿 (1)，$A(q)=1-q^2\kappa/2+o(q^2)$ 只作用于固定 $z_0$ 的磁预解波。因 $J$ 交织质量，
$$
 2b^2 A(q)J R_z=
 \left(\frac b\lambda+\frac{vq}{\lambda^2}
       +\frac{q^2}{\lambda^2}\Big(\frac{2v^2}{D_0}-\frac12\Big)\right)
                \mathbf x-b^2 q^2\kappa J R_{z_0}+o(q^2).
$$
$k\odot(n/\lambda-qe/\lambda^2)$ 的 Ward 收缩给前两项，$2\mathcal U_{n\bar n}\to2a\mathbf x/\lambda$，故得到该稿 (2) 的两行。实参数前提下未发现此处的差错。当 $z_0\to -M^2$ 时 $\lambda\to0$，固定 Jacobian 余量和另一序的频差间隙都已失去，不能直接外推上述证明。


## 反序低能带

现在取固定外磁波 $\psi=\phi(f)\Omega$，其中 $\widehat f$ 光滑且支在一枚固定能量紧盒内。选 $1<\gamma<2\alpha$。若 $E_R$ 是 $0<H\le R$ 的投影，则
$$
        \boxed{\quad \|E_R\phi(0)\psi\|\le C_{f,\gamma} R^\gamma
                                      \qquad(0<R\le1).\quad}         \tag{1}
$$
$\phi(0)$ 先按点型和能带限制使用。右边对每份固定外动量紧盒只需 $f$ 的有限阶 Schwartz 半范数。$\psi$ 可同时在两根 Lorentz 推进和空间转动上任取固定次数导数。

证明时取 $\widehat g=1$ 于固定外能带和 $H\le1$ 的动量差集邻域，$\widehat g$ 光滑紧支，则左边的点型可准确更换为 $\phi(g)$。把 $f,g$ 作半径 $r=R^{-\delta}$ 的时空光滑截断，$\delta>0$ 很小。由[磁场能量图 (2)–(4)](../../20261211-ising-kac-fold/modular/energy.md)，在任一固定能量图中乘积的误差是任意 $r$ 逆幂。将窗分成实虚部后逐项处理。一枚实窗 $h$ 的自伴闭包记为 $Z_h$，取奇的谱截断 $Z_{h,n}=Z_h\mathbf1_{|Z_h|\le n}$。截断从属于略扩大的局部代数，范数至多 $n$。用 $n=R^{-\delta}$。两枚截断的乘积与原乘积在真空上有任意 $n$ 逆幂误差。确实先对左因子用 $\|(Z_h-Z_{h,n})v\|\le n^{-j}\|Z_h^{j+1}v\|$，$v$ 是原右因子真空波，再改右因子只多付左截断范数 $n$。各固定次幂上盖对 $r\ge1$ 一致。由[局域偶投影 (2)](../orbit/strict.md#由有界算子得到能量幂)的逐切线证明及几何换单位，半径 $Cr$ 的偶算子给 $C(rR)^{2\alpha}n^2$。取 $\delta$ 充分小即得 (1)。推进导数只作用于 $f$，零点磁场为标量。光滑能量截断可在每一所需小带上取恒一后再微分。

特别在整段 $0<K^0\le R$，若 $D_B(K)$ 表示反序矩
$\langle\psi,\phi(0)T_B(K)\Omega\rangle$，$B$ 为任一固定实分量，以实时间 Fourier 谱测度解释，则
$$
                  |D_B|(\{0<K^0\le R\})\le C_{f,\gamma}R^{3+\gamma}.
                                                                    \tag{2}
$$
这是 (1) 乘应力真空波的 $O(R^3)$，用正交谱测度的 Cauchy 不等式即可。允许乘动量有界 Borel 窗。没有把正序的应力也放在真空上。

## 反序 Cauchy 核到零向顶点

令 $\Pi_{\Theta}$ 为单迹真空波闭空间投影，采用 $d\rho_0(m)d^2\mathbf k/(2E_m)$ 的标量谱单位，单迹点波为 $-m^2$。固定一个能量截断，在 $H\le2$ 为一。记
$$
       z_f(m,\mathbf k)=
              (\Pi_{\Theta}\phi(0)\psi)(m,\mathbf k)
$$
带这个截断。只讨论有界中间能量的反序 Cauchy 核，常数和整体号省略。对实 $k=(k^0,\mathbf k)$ 的类空侧，以及固定空间动量、$\Re k^0\le |\mathbf k|$ 的复侧，置
$$
    B_f(k)=\int
          \frac{m^2\,\overline{z_f(m,\mathbf k)}}{2E_m(E_m-k^0)}
                                                    \,d\rho_0(m).   \tag{3}
$$
所得结论按下列空间平均使用。对 $\varepsilon\downarrow0$、$|k^0|\le C\varepsilon,\ \Re k^0\le|\mathbf k|,\ |\mathbf k|\le C\varepsilon$，有一份与 $\varepsilon$ 无关的仿射函数 $P_f(k)$ 使
$$
       \boxed{\quad
       \varepsilon^{-2}\int_{|\mathbf k|\le C\varepsilon}
                 |B_f(k)-P_f(k)|\,d^2\mathbf k
                              \le C_{f,\gamma}\varepsilon^\gamma .
              \quad}                                               \tag{4}
$$
允许 $k^0$ 是空间动量的任意可测函数，特别可在有角、径宽的实零向壳上或加虚频。也可选平滑频差截断，在零附近恒一。若使用 (3) 的 Cauchy 核，只取 $m>0$，无质量零原子。


对 $m\le C'\varepsilon$，利用 $E_m-\Re k^0\ge m^2/(E_m+|\mathbf k|)$，(3) 的标量系数至多一。所以低质量贡献的平均绝对值至多
$$
    C\varepsilon^{-2}\|E_{C''\varepsilon}\phi(0)\psi\|
     \left(\int_{m\le C'\varepsilon,\,|\mathbf k|\le C\varepsilon}
                               E_m\,d^2\mathbf k\,d\rho_0(m)\right)^{1/2}
      \le C_{f,\gamma}\varepsilon^\gamma .
$$
较高质量取 $R\le m<2R$，$R\ge C'\varepsilon/2$，选 $C'$ 使这里 $|k^0|/R,|\mathbf k|/R\le1/4$。在速度变量 $\mathbf v=\mathbf k/m$ 的 $|\mathbf v|<1$ 中，Lorentz 推进向量场为 $\sqrt{1+|\mathbf v|^2}\partial_{v_j}$。该标量谱上没有额外内部标架。由 (1) 对推进导数的版本，
$$
        \int_{R\le m<2R} m
           \|z_f(m,m\,\cdot)\|_{H^4(|\mathbf v|<1)}^2\,d\rho_0(m)
                         \le C_{f,\gamma}R^{2\gamma}.
$$
确实能量与 $R$ 可比，空间测度为 $m\,d^2\mathbf v/(2\sqrt{1+|\mathbf v|^2})$。小 $R$ 的固定截断在此恒一。为避免微分带边界，可先用在该块的某个推进邻域恒一的能量窗，求导后再限制。较大 $R$ 只在固定紧片上用点型界。由二维 Sobolev 嵌入和 $\rho_0([R,2R])\le C R$ 得
$$
        \int_{R\le m<2R}
            \|z_f(m,m\,\cdot)\|_{C^2(|\mathbf v|\le1/2)}d\rho_0(m)
                            \le C_{f,\gamma}R^\gamma .
$$
所以 (3) 的每一质量段在 $|k^0|,|\mathbf k|\le R/4$ 上有第 $j$ 阶导数界 $C R^{\gamma-j}$，$0\le j\le2$。各段零点的一次 Taylor 式绝对可和，定义 $P_f$。低质量段一次 Taylor 和在所需窗中为 $O(\varepsilon^\gamma)$。高质量段余项按 $\sum_{R\gtrsim\varepsilon}\varepsilon^2R^{\gamma-2}$ 求和给 (4)，这里 $1<\gamma<2\alpha<2$。证明不涉及 $m$ 的导数。

(4) 不是正序矩 $\langle\psi,T(k)\phi(0)\Omega\rangle$ 的上盖。对 $k^2<0$ 的真实跳跃，反序本来就是零。此页只在顶点控制经反序 Cauchy 核得到的非局部项，不能据此消去[磁压力对角 (1)](../../20261211-ising-c4-02-entropy/ray/diagonal.md)中的正序贡献。
