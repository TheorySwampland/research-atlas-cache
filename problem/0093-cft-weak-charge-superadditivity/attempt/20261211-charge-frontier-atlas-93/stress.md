# 应力张量的二阶空间矩与径向谱权

**条件定理。** 下面把[因果矩](causal.md)中的形状场 $x$ 换成径向场 $\rho$，同时研究第 3 轴荷密度 $p$ 和能量密度 $e$。在平衡局域极限及下述平坦真空极点输入下，三者的第一能量矩无高频损失，而且对每个球谐有
$$
e=p+\frac{\lambda}{2}\rho,\qquad \lambda=\ell(\ell+1)
\tag{1}
$$
作为能量加权的软向量等式。这里 $p$ 是荷密度，按[二次型](cutoff.md)的记号是 $P_p$，并非相位本身。特别地，径向零模的第一能量矩是完整的。这给出[频带下界](descent.md)所需的半单位。证明不用假定径向振子的频率等于一。

## 归一化

令 $\Psi_q$ 是 $Q=q,F=0$ 的最低态，$E/q\to\mu$。选定内禀及空间不可约表示后对空间自旋作旋转平均。采用[领先下界](projection.md)的局域矩与平衡真空输入，加入应力张量、$Q$ 流和 $F$ 矩映射的近片矩。使用单位柱面的算符记号，场先涂抹宽度为 $T/q$ 的实偶时间窗，$\int g=1$。设
$$
r_*^2=\mu/\pi,\qquad A=1/(4\delta),\qquad
c_\rho=\frac{1}{2 A r_*},\quad
c_p=\frac{1}{\sqrt A\,r_*},\quad c_e=\frac{2}{r_*}.
$$
对实球谐 $Y$，$\int Y^2d\Omega=1$，取
$$
\rho(Y)=\frac{c_\rho}{\sqrt q}\int YJ_F,\qquad
p(Y)=\frac{c_p}{\sqrt q}\int Y j^Q_0,\qquad
e(Y)=\frac{c_e}{\sqrt q}\int Y T_{00}.
$$
可减去期望，不改变第一矩。三个算符都保持两个味荷。对 $a,b\in\{\rho,p,e\}$ 以
$$
m_{ab}(\ell)=\langle[a(Y),[D,b(Y)]]\rangle
=2\operatorname{Re}\langle a(Y)\Psi_q,(D-E)b(Y)\Psi_q\rangle
$$
定义实对称非负矩阵，暂略去 $q,T$。

## 所用平坦输入

取物理平面静态真空，设 $A_\rho=c_\rho J_F,A_p=c_p j^Q_0,A_e=c_e T_{00}$。定义
$$
F_{a,T}(k)=
\int d^2y\,e^{ik\cdot y}
\langle[A_a(g_T,y),[H_{\rm flat},A_a(g_T,0)]]\rangle .
$$
这里的相对坐标积分按[平坦 Gram](projection.md)的方式定义，可同时平滑平均中心。因果支撑使其在 $k=0$ 附近解析。令 $h_\rho=0,h_p=1,h_e=2$。只用到
$$
\lim_{T\to\infty} [|k|^{2h_a}]F_{a,T}(k)
=\begin{cases}1 & a=\rho,p,\\ 1/4 & a=e.\end{cases}
\tag{2}
$$
方括号取 Taylor 系数。这里应力张量的系数是一项新增的物理输入。

例如，下列标准平坦谱假设足以给 (2)。对径向标量，$m_F=Ar^2$，$c_\rho\,dm_F=dr$，故无质量原子权为一。对流，$c_p |K_Q|=1$，故时间分量的无质量极点有权 $|k|^2$。对共形应力张量，在平坦真空线性化的改善项为 $(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)r^2/8$，时间分量乘 $c_e$ 后为 $-\Delta\rho/2$，故质量零原子权为 $|k|^4/4$。若无其他极点，且各连续部分在以上幂次提出后为局部有限温和的质量谱，则它们在 (2) 中消失。具体说，守恒自旋一的 $00$ 极化给 $|k|^2$，守恒无迹自旋二的 $00,00$ 极化给常数乘 $|k|^4$。非零质量幂可并入谱测度。第一矩消掉通常的 $2\omega$ 分母，余下的相应系数是 $\int|\widehat g(Tm)|^2d\varrho(m^2)$。由支配收敛只留质量零原子。也可直接采用 (2)，无须假定完整谱密度的形式。

## 空间次数

写 $\lim_*$ 为先 $q\to\infty$ 后 $T\to\infty$。固定 $T$，由于局域性，两个中心的角距被限制在 $O_T(1/q)$。按加法定理平均 $Y$ 的磁量子数后，相对角因子是 $P_\ell(\cos\theta)$，常数归一使 $Y$ 的对角积分为一。将场换成半径 $q$ 的物理单位，则 $a(Y)$ 每单位物理面积的系数为 $c_a q^{h_a-3/2}Y$，这里 $c_a$ 乘的是原场。中心面积给 $q^2$，$D=q H_q$ 多给 $q$，故近片矩的总前因子为 $q^{h_a+h_b}$。

对 $\cos\theta-1$ 作 Taylor 展开到 $k_{ab}=\lfloor(h_a+h_b)/2\rfloor$。多项式 $P_\ell^{(k)}(1)$ 是 $\lambda$ 的 $k$ 次多项式，故对每个固定 $T$
$$
m_{ab}(\ell)=\sum_{k=0}^{k_{ab}} d_{ab,k}(q,T)\lambda^k +o_q(1).
\tag{3}
$$
局域矩的有限阶半范数使余项对所有 $\ell$ 至多另乘固定多项式。理由是每个被略去的幂在物理相对坐标上连同固定阶导数都是 $O_T(q^{-2(k_{ab}+1)})$，而球谐多项式及其导数在 $[-1,1]$ 上至多多项式增长。低阶系数暂时可能发散，不能未经检查就对整式取极限。

对三个对角元，最高次项直接由平坦输入决定。设 $y$ 是物理切平面相对坐标，$k=h_a$，则
$$
q^{2k}\frac{(\cos\theta-1)^k}{k!}
[\lambda^k]P_\ell^{(k)}(1)
\longrightarrow \frac{(-1)^k |y|^{2k}}{4^k(k!)^2}.
$$
右侧恰是二维平面波作方向平均后的 $|k_{\rm flat}|^{2k}$ 系数。因此 (2) 给出三个最高次系数 $1,1,1/4$。对所有含 $p,e$ 的元，常数项在 $\ell=0$ 消失，因为相应积分是精确守恒量。还剩 $m_{\rho e},m_{pe},m_{ee}$ 的一次系数。

## 第一球谐的共形校准

取 $Y=\sqrt{3/(4\pi)}\,n_i$，$n$ 为外法向，$i$ 固定。按径向共形代数
$$
\int n_i T_{00}=(P_i+K_i)/2,\qquad
K_i\Psi_q=0,\qquad \|P_i\Psi_q\|^2=2E .
$$
这里 $P_i,K_i$ 是平移和特殊共形生成元，$P_i^\dagger=K_i$。第一式由两生成元在单位球上的共形 Killing 场相加后切向分量相消得到。时间涂抹仅在能差一上给 $\widehat g(T/q)\to1$。另有
$$
\left\langle\left[K_i,\int n_i J_F\right]\right\rangle=M_F/3,\qquad
\left\langle\left[K_i,\int n_i j^Q_0\right]\right\rangle=2q/3 .
$$
确实两场在空间平均的平稳态中分别有常值期望 $M_F/(4\pi)$ 和 $q/(4\pi)$。特殊共形变换的径向及球面导数期望消失，径向矢量分量的标架旋转只涉及切向流，平均为零。余下的标度项分别为 $n_i$ 和 $2n_i$ 乘原期望。故由 $M_F/q\to1/\mu$，有
$$
\lim_*m_{ee}(1)=3,\qquad
\lim_*m_{\rho e}(1)=1,\qquad
\lim_*m_{pe}(1)=2 .
$$
这些有限值也在各固定 $T$ 的大球极限成立，因而控制了 (3) 中所有尚未确定的系数。于是
$$
\boxed{\quad
\lim_*m(\ell)=
\begin{pmatrix}
1&0&\lambda/2\\
0&\lambda&\lambda\\
\lambda/2&\lambda&\lambda+\lambda^2/4
\end{pmatrix}.\quad}
\tag{4}
$$
第三行是前两行的线性组合。正性使任何频带上的实向量 $e-p-\lambda\rho/2$ 的能量加权模平方趋零，这就是 (1)。

## 为什么零模的一阶权不会跑到高能

取上述实对称第一矩谱矩阵，沿共同子列在 $[0,\infty]$ 上取弱极限。按[因果矩](causal.md)的同一论证，有限频率部分与固定物理时间窗的选择无关。令 $S(\ell)$ 为此部分的总质量，含可能的零点质量，令 $L(\ell)=\lim_*m(\ell)-S(\ell)$。两矩阵均半正定。有限频率部分的余弦核由交换子的时间导数和对插入次序作实对称化得到。由 (3) 的角多项式界可取分布极限，故在时间零只支撑于空间对角。旋转不变性使 $S_{ab}(\ell)$ 为 $\lambda$ 的多项式。由 $0\le S\le\lim_*m$ 与矩阵 Cauchy，各次数至多 $k_{ab}$。于是 $L$ 的各元也有同一限制。

因 $p$ 的零角模无质量，必有
$$
L_{\rho\rho}=\alpha,\qquad L_{pp}=\beta\lambda,\qquad
L_{\rho p}=0,\qquad \alpha,\beta\ge0 .
$$
由 (4) 的核向量，$L_{ee}=\alpha\lambda^2/4+\beta\lambda$。在 $\ell=1$，$e$ 只产生能差一的普通共形后裔，因此 $L_{ee}(1)=0$。代入 $\lambda=2$ 得 $\alpha=\beta=0$，遂 $L=0$。特别地，对
$$
\rho_0=\frac{\delta}{\sqrt{\mu q}}\int J_F
$$
的正频第一矩软极限有总质量一。这里 $\rho_0$ 仍按上述约定先作物理时间涂抹。不能据此将 $\rho_0$ 的全部未加权方差或其频率分布当作已知。

## 说明

关键是同时使用二阶空间密度 $e$ 和一阶空间密度 $p$。只看 $J_F$ 时没有[内部升算符](sum.md)一样的锚点。精确的 $\ell=1$ 能量密度与 (4) 合起来才排除了高频损失。新增输入 (2) 属于平坦局部真空的响应数据，尚无由题面本身推出它的证明。
