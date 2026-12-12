# 全部标记的逐动量热半群和零动量投影

采用[联合闭型](form.md)、[交织](transfer.md)及[已列联合入域候选输入](README.md#最新输入及应用)。另用 t16x [参考换元](../../20261211-ising-kac-fold/mirror/band.md)、[远参考 (1)–(3)](../../20261211-ising-kac-fold/mirror/reference.md)、05 [单点谱标架](../../20261211-ising-c4-05/evolution/frame.md)、[二次势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md)、[平移和 (1)](../../20261211-ising-c4-05/energy/zero.md)和[谱带 (1)–(4)](../../20261211-ising-c4-05/energy/band.md)。下文区分单点标记空间与平移和空间，保留闭梯度的正交补。各表述均在一枚实际切线上，不取轨道平均。

## 水平平移与热半群

以 $y$ 为中心的正磁窗记为 $H_y$，高度和宽度固定，$H=H_0$，$b_y=D_y u_{H_y}$。$b_y$ 在每个紧片有确定的正上下界。用 $\tau_y$ 表将底面记录平移到以 $y$ 为新原点的坐标。定义单点空间
$$
    \mathscr H=L^2(\nu),\qquad
    \nu(a)=E\int_{[0,1)^2}a(\tau_y\xi)\, b_y^2\,M(dy).
$$
这是有限测度。不要求它对原真面律绝对连续。换参考的能量测度定义及水平平移不变性给
$$
     E[b_y^2 a(\tau_y\xi)M(dy)]=\nu(a)\,d^2y,
$$
先对任意有界 Borel 测试。于是对 $\mathscr E=L^2(\pi M)$ 作酉识别
$$
       v_y(\xi)=b_y(\xi)\,w(y,\tau_y\xi),\qquad
       w\in L^2(\mathbb R^2;\mathscr H).
$$
此处正比值的版本在紧集可先以固定参考的有界比值取共同连续版本。平移下的换参考把 $\mathscr E$ 的对应作用变成只平移 $w$ 的第一变量，且与 $S_t=\exp(-tK)$ 对易。确实对每枚固定水平平移先用两正参考的共轭，所用测度和应力资料再同时换位置，给同一闭型和同一代数闭包。$S_t$ 保正。

以 $\exp(-ip\cdot y)$ 作 Fourier 变换。有对**每个** $p\in\mathbb R^2$ 定义的非负自伴算子 $K_p$，对 $t>0$ 有
$$
 \boxed{\quad
      \widehat{S_t w}(p)=S_t(p)\widehat w(p),\qquad
      S_t(p)=e^{-tK_p},\qquad
           |S_t(p)v|\le S_t(0)|v|\quad(v\in\mathscr H).
 \quad}                                                            \tag{1}
$$
第一式作为二次空间等式，其余逐动量。$S_t(p)$ 对 $p$ 强连续。固定任一 $\lambda>0$ 时 $(\lambda+K_p)^{-1}$ 也强连续。

证明。对固定 $t$ 和非负 $v,w\in\mathscr H$，将 $S_t$ 的输入、输出分别与这两枚向量配对得到水平面上的正平移不变算子。其卷积核是非负有限测度 $\eta_{w,v}$，总质量不超过 $\|v\|\|w\|$。例如先用 Fourier 乘子的分布核表示，非负性由用正光滑单位质量窗逼近点后与任意非负测试配对得到。总质量用同一归一大方片的两端自相关趋一及 Fatou。故各点都可取 Fourier 变换定义算子 $S_t(p)$。有限简单相位分割和正性给
$$
       |\langle w,S_t(p)v\rangle|\le
                    \langle |w|,S_t(0)|v|\rangle
$$
对复向量也成立，得 (1) 的支配。自伴性由配对连续性得到。

说明强连续。对 Borel 集 $B$ 定义 $\langle w,N(B)v\rangle=\eta_{w,v}(B)$，由线性延拓。固定 $v\ge0$ 时，$0\le N(B)v\le S_t(0)v$。在 $B$ 递减到空集时，该非负向量按弱配对趋零，又受共同二次函数支配，故二次范数趋零。于是 $p'\to p$ 时，截到半径 $R$ 的位移只需付 $R|p'-p|\,\|S_t(0)|v|\|$，余下只付 $2\|N(B_R^c)|v|\|$。这些上盖可先在位移变量用简单函数，再对每枚标量测度积分。故 $S_t(p)$ 强连续。由整体半群律和强连续性，$S_t(p)S_s(p)=S_{t+s}(p)$ 对每个 $p$ 成立。

在 $t\downarrow0$ 时，对任一 $v\ge0$，$\eta_{v,v}$ 的总质量至多 $\|v\|^2$。其与一个非负、紧支、二次归一水平窗的自相关的积分趋于 $\|v\|^2$，这是整体半群强连续。该自相关只在零处为一，故 $\eta_{v,v}$ 趋于 $\|v\|^2$ 倍零点质量。于是 $\langle v,S_t(p)v\rangle\to\|v\|^2$，压缩性给强连续到零。由非负向量的张成得到完整半群，预解式用 Laplace 积分。这里没有从几乎处处的分解擅自指定 $p=0$ 的算子。

## 每个动量上的同一组环带

对 $v\in\mathscr H$ 写 $v_y^p=b_y e^{ip\cdot y}v(\tau_y\xi)$，只在局部使用。设
$$
    \mathfrak j_p(v)=
       E\int_{y\in[0,1)^2}\int_{z\in P}
        k(y,z)h_\infty(y)h_\infty(z)
        \left|\frac{v_y^p}{h_\infty(y)}-
                   \frac{v_z^p}{h_\infty(z)}\right|^2 M(dy)M(dz).
$$
远参考的比例协变由其在无穷远的唯一比值给出，故上式对 $y$ 平移不变，换任一方片再除以面积相同。记 $\mathcal P_s\in\mathscr H$ 为[环带序列](series.md)中 $P_s$ 的平移协变单点向量，即 $P_s(y,\xi)=b_y\mathcal P_s(\tau_y\xi)$。这些向量在所有动量中是**同一份**。则
$$
 \boxed{\qquad
     \sum_{s\in2^{\mathbb Z}}|\langle v,\mathcal P_s\rangle|^2
            \le C_q\,\mathfrak j_p(v)
            \le C_q\,\|K_p^{1/2}v\|^2\qquad(p\in\mathbb R^2).
 \qquad}                                                          \tag{2}
$$
右端型外按无穷理解。特别 $\|K_p^{-1/2}\sum_s a_s\mathcal P_s\|\le C_q^{1/2}\|a\|_{\ell^2}$ 对每个 $p$ 一致。左端不含 $p$，可在中间取所有 $p$ 的下确界。这里 $\mathcal P_s$ 不表示远参考的片内投影。

证明第一步。对 $v_y^p$ 与 $e^{ip\cdot y}P_s$ 同时在边长 $L$ 的二幂大方片中配对，除以面积。结果恰为 $\langle v,\mathcal P_s\rangle$。按[环带序列 (4)–(6)](series.md)的证明作嵌套投影。将其中的 $J_\ell^2$ 限在大方片并除以 $L^2$，只使用 $\ell\le L$。该量独立于更大的二幂 $L$，由两槽共同平移后公共相位消去。各档之和至多 $C\mathfrak j_p(v)$，因为原证明 (5) 的系数对任一对位置可和，只用大方片内部的跳跃。源侧 $N_\ell^2$ 同样限片并除以面积，右边取 $A_s=1$，当 $L\ge s$ 成立。在最大一档末端另有 $N_L$ 乘 $\|v\|$ 的项，按该证明 (6) 对固定 $s$ 在 $L$ 趋于无穷时消失。于是同一卷积估计证明 (2) 首步。这没有将一个平面波视为整个平面上的二次向量。

为证第二步，把 t16x 远参考的 $\mathfrak j_\infty\le\mathfrak h$ 以 (1) 的 Fourier 坐标写出。对左边可先将 $y,\ z-y,\ \tau_y\xi$ 作为积分变量。由于按共同平移换参考，除去 $d^2y$ 后其余的测度和梯度比不依赖 $y$。具体可将权并为
$$
       k(y,z)\,b_y^2\, h_\infty(z)/h_\infty(y)\,M(dy)M(dz)
$$
再将括号中两项换成 $w(y,\tau_y\xi)$ 与
$b_z h_\infty(y)w(z,\tau_z\xi)/(b_y h_\infty(z))$。这是在 $\pi$ 下取期望后的平移平稳核，互隔紧环带上各比例有固定比值上盖。用 Plancherel，必要时先切去 $z=y$ 与无穷远，再单调恢复，得到
$$
          \int \mathfrak j_p(\widehat w(p))\,d^2p
                    \le\int\|K_p^{1/2}\widehat w(p)\|^2\,d^2p .
$$
作用到 $\widehat w(p)={\bf1}_{B}(p)(1+K_p)^{-1}v$，$B$ 任取有界可测集，故不等式对几乎每个 $p$ 成立。左边对 $(p,v)$ 是下半连续型。确实固定分离紧环带，两个标记槽分别按 $y$ 的面积和转移后的 $\nu$ 切片。若 $v_n\to v$ 于 $\mathscr H$，抽取 $\nu$ 几乎处处收敛的子列，两标记均适用，因为两槽边际对 $E_\pi M$ 作为**联合面记录与位置的测度**绝对连续，随后用 Fatou 即可。右边在上述预解式输入上连续，因为 $K_p^{1/2}(1+K_p)^{-1}$ 用连续谱演算和 (1) 即得强连续性。因此先对每个固定 $v$ 得所有 $p$ 的不等式，最后在每个 $p$ 用算子域逼近型域。证毕。

## 平移和空间的真实投影

用 05 [零动量](../../20261211-ising-c4-05/energy/zero.md)中的 $\mathcal K_0,\Lambda$，只取翻号偶的中心化面读数。记 $U:\mathcal K_0\to\mathscr H$ 如下。对任一局部有界翻号偶底面函数 $F$，令 $u_t=e^{-tA}F$，写 $V_{F,t}(p)$ 为 $D u_t$ 在 (1) 坐标中的 Fourier 变换。则有唯一等距映射
$$
       U\Lambda^{1/2}e^{-t\Lambda}F=V_{F,t}(0),
                   \qquad S_a(0)U=Ue^{-a\Lambda} .                \tag{3}
$$
确实 $D u_t$ 的纤维范数随位置为一次可积。远处双端振幅给 $O_{F,t}((1+|y|)^{-3/2-p_*})$，其中 $p_*>1$ 是壁臂指数，见[全平面尾](tail.md)的两段法。故 $V_{F,t}$ 连续。把 $F$ 的支撑平移并按大方片作积分，除以面积平方根。梯度亦作同样平均。算其范数平方时，位置频率上的单位窗平方趋于零动量点质量，故极限是 $\|V_{F,t}(0)\|^2$。另一侧直接用 $D^*D=A$ 与平移和的半群。对固定正时间的有界函数 $\lambda e^{-2t\lambda}$，将它看作 $e^{-\lambda}$ 的连续函数，用多项式一致逼近及该平移和的二次范数一致有界，极限就是 $\|\Lambda^{1/2} e^{-t\Lambda}F\|_0^2$。极化及 $\ker\Lambda=0$ 给 (3)，交织按 (1) 和连续性在零动量恢复。相同论证允许正高度任意有界紧支偶读数的面预测，因为仍可先留一段正间隔，再使用 05 平移和稿的局部面片逼近。

令 $q(z)=|z|^2\chi(|z|)$，$\mathcal P_s$ 取零高度极限。按 05 [谱带稿](../../20261211-ising-c4-05/energy/band.md)定义 $C_s$。写 $\Theta_t\in\mathcal K_0$ 为高度 $t$ 的迹预测，$Q_t\in\mathscr H$ 是 05 [二次势](../../20261211-ising-c4-05/energy/potential.md)中面权 $|z|^2/2$ 的单点能量向量。则
$$
 \boxed{\quad
       U^*\mathcal P_s=-\Lambda^{-1/2} C_s,\qquad
       Q_t=U\Lambda^{-3/2}\Theta_t .
 \quad}                                                            \tag{4}
$$
第一式同 (3) 的稠密向量配对，正是[环带公式 (3)](series.md)对位置积分，及 05 谱带稿 (4) 后对 $(C_s,e^{-t\Lambda}F)_0$ 的识别。$\Lambda^{-1/2} C_s$ 由该端 $\Lambda^{-1} C_s$ 及 $C_s$ 的范数上盖存在。第二式由两次守恒
$$
     Q_t=\int_t^\infty(a-t)V_{\Theta,a}(0)\,da ,
$$
以及 (3) 得到。这里 $V_{\Theta,a}$ 是该点壳的预测梯度，$\|V_{\Theta,a}(0)\|\lesssim a^{-5/2}$，故强积分可用。

当 $\sum_s\chi(d/s)=1$ 时，由 (4) 及 05 谱带稿 (4) 得
$$
       \sum_s S_t(0) U U^*\mathcal P_s=2 Q_t ,\qquad t>0.           \tag{5}
$$
强绝对收敛可用 05 零动量上盖算出。小 $s$ 用
$\|\Lambda^{-1/2}e^{-t\Lambda} C_s\|_0\le C t^{-1/2}(s/t)^\eta$，由积分 $\|e^{-a\Lambda}C_s\|_0\le C s^\eta a^{-1-\eta}$。大 $s$ 用 $C s^{-1/2}$。因而 (5) 在实际梯度扇区给精确端点，(2) 则在全标记空间同一适用于每个动量。不能从 (2) 把 (5) 中投影自动去掉，也未迫使右端为零。
