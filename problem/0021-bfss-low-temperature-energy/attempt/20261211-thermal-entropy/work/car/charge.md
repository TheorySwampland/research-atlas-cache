# 任意强度的规范 Casimir 及其热压极限

这是对[有界费米归约](../compact/reduction.md)中群罚项的全逆温检验。用本次 `macro` 子代理提出的径向控制法，直接比较有限秩 Brownian 熵控制和确定性粒子流。这里先不加入一般的非二次动力学。末节给出一类可以同时加入的正扰动。

## 模型和结论

取固定有限个群 $U(m_v)$，$m_v=r_v n$，$r_v$ 固定正整数。允许以下完整复费米一粒子种类及其张量积外代数。

* 一个节点的完整伴随模 $\mathbb C^{m_v}\otimes\overline{\mathbb C^{m_v}}$。
* 一对矩形模，在两节点各取基本或对偶表示，另一种取整个表示的共轭。

每一类可取固定有限重数。矩形对内两个粒子能相同。粒子数为 $\mathcal N_a$，实单粒子能 $\omega_a$ 任意。对全 $U(m_v)$ 生成元取题定迹归一化 Casimir $\mathcal C_v$。则
$$
 \lim_n n^{-2}\log\operatorname{Tr}\exp\!\left[
   -\beta\left(\sum_a \omega_a\mathcal N_a+
                      \sum_v\kappa_v\mathcal C_v/m_v\right)\right]
\tag{1}
$$
对所有 $\beta>0,\ \kappa_v\ge0$ 存在。任意固定一部分 $\kappa_v$ 还可换成无穷，即精确限制该群的 singlet。原伴随模可去掉无作用的中心。这里矩形对使用原始 $f,g$ 粒子约定，故对应实际辅助 $U(K)$ 两个相反电荷。物理群及九个辅助群可以同时出现。

对 $z_a=e^{-\beta\omega_a}\ne1$，定义
$$
 \begin{aligned}
 \Phi(q)&=\sum_{\rm adj}r_v^2
   \int_0^1\int_0^1\log|1+z_a e^{\mathrm i(q_v(s)-q_v(t))}|\,ds\,dt\\
 &\quad+\sum_{\rm pair} 2r_v r_w
   \int_0^1\int_0^1\log|1+z_a e^{\mathrm i(\pm q_v(s)\pm q_w(t))}|\,ds\,dt .
 \end{aligned}
\tag{2}
$$
$q_v$ 是角坐标的有序分位函数，最大值与最小值之差不超过 $2\pi$，不必以零为中心。$\Phi$ 有界，在各 $L^2(0,1)$ 度量下一致 Lipschitz。固定 $0<T_v=2\beta\kappa_v<\infty$ 的各节点令
$$
 E(q)=\int_{s<t}-\log(2\sin((q(t)-q(s))/2))\,ds\,dt,
$$
其中标量势在 $(0,2\pi)$ 外取 $+\infty$，故 $E$ 为下半连续凸函数。对固定 $\epsilon>0$ 小，从
$q^\epsilon(s)=\epsilon(s-1/2)$ 出发，取确定控制 $u_v\in L^2([0,T_v]\times[0,1])$，解
$$
 \dot y_v+\partial E(y_v)\ni u_v .
\tag{3}
$$
$T_v=0$ 时终点固定在零。$T_v=\infty$ 的节点不使用流，直接变分取任意有限 $E$ 的角分布。则 (1) 等于
$$
 \lim_{\epsilon\downarrow0}\sup
 \left\{\Phi((y_v(T_v))_v)
    -\sum_{0<T_v<\infty}\frac{r_v^2}2\int_0^{T_v}\|u_v\|_2^2\,dt
    -\sum_{T_v=\infty}2 r_v^2 E(q_v)\right\}.
\tag{4}
$$
无穷节点的终点记号指选定的 $q_v$。若有 $z_a=1$，(4) 按 $\omega_a$ 从非零值趋零后的连续极限理解。

## 有限秩的正角积分

对每个节点取独立的酉 Brownian 运动，生成元 $\Delta/(2m_v)$，从单位元出发，时长 $T_v$。若 $\kappa_v=\infty$ 取 Haar。群表示的矩阵元满足该拉普拉斯方程，取期望给出 $e^{-\beta\kappa_v\mathcal C_v/m_v}$ 或精确平均投影。各粒子数和群作用对易，外代数迹给相应的 $\det(1+z_a U)$。自环的角差成正反对，矩形对的特征标为模方，故积分核正，恰为 $\exp(n^2\Phi)$。没有把一般相互作用的扭曲迹当作正函数。

在有限正时长的节点将起点改成 $e^{\mathrm i P_m q^\epsilon}$ 的对角矩阵，$P_m$ 为等长 $m$ 格的区间平均。用同一 Brownian 左乘，原终点与新终点算符范数相差至多 $\epsilon$。每个 $\det(1+zU)$ 的对数模按维数归一化后 Lipschitz，因最小奇异值至少 $|1-z|$，比较奇异值逐项即可。因此变动归一化热压至多 $C_z\epsilon$。这一步使初始角位于严格内点，成本在取秩极限后再消除。

## 排序角的熵控制

暂取单节点 $m$，在连续提升的腔
$\theta_1<\cdots<\theta_m<\theta_1+2\pi$ 内，取归一化内积 $m^{-1}\sum_i x_i y_i$。定义
$$
 E_m(\theta)=m^{-2}\sum_{i<j} -\log\!\left(2\sin
                       ((\theta_j-\theta_i)/2)\right).
$$
径向运动为
$$
 d\theta=-\nabla_m E_m(\theta)\,dt+m^{-1/2}dB,
 \quad (-\nabla_m E_m)_i
      =\frac1{2m}\sum_{j\ne i}\cot((\theta_i-\theta_j)/2).
\tag{5}
$$
由 Weyl 密度 $h^2$ 的散度式得到 (5)，$h=\prod_{i<j}2\sin((\theta_j-\theta_i)/2)$。写 $h$ 为等间距中心化频率的指数行列式，得 $\Delta_{\rm flat}h=-c_m h$。故 $e^{-c_m t/(2m)}/h(\theta(t))$ 在边界停时前为正局部鞅。用 $h\downarrow0$ 的停时排除有限时间碰撞，中心只有普通一维 Brownian 漂移。初值固定严格分离即可，不需一致起始间隔。

对所有有限正时长节点的终点函数 $e^{n^2\Phi}$ 做最优概率倾斜。可先固定独立的无穷时长节点。由于有限秩终点函数平滑严格正，令 $H$ 为剩余 Brownian 时长的条件期望，$H/H_{\rm initial}$ 是最优密度鞅。不同节点可在同一参数区间重标时间运行。Itô 及 Girsanov 给每节点额外的适应漂移 $u=m^{-1}\nabla_{\rm flat}\log H$（写回该节点的时钟），相对熵为
$$
 \frac{m^2}{2}\mathbb E\int_0^T\|u\|_m^2\,dt
$$
的各节点之和。反向用任意确定 $L^2$ 控制作 Cameron–Martin 倾斜，得到相同成本下的下界。这里只需要最优终点倾斜给上界和确定控制给下界。

对每条控制路径以相同 $u$ 解确定方程
$\dot y=-\nabla_m E_m(y)+u$。有限能量控制不能使 $E_m$ 在有限时间爆炸，因
$$
 E_m(y(t))+\tfrac12\int_0^t\|\dot y\|_m^2
        \le E_m(y(0))+\tfrac12\int_0^t\|u\|_m^2.
$$
对随机角和确定方程之差用 Itô，凸性给 $\mathbb E\|\theta(T)-y(T)\|_m^2\le T/m$。所以除以 $n^2$ 的最优值与格点版 (4) 相差至多 $C_{z,r,T}/\sqrt n$。上界中每条实现的适应控制路径都不超过确定控制上确界。该误差对任何已固定的 Haar 节点一致。

## 控制极限

把 $m$ 格点视为 $L^2(0,1)$ 的阶梯函数，$E_m$ 忽略同格内的配对。若 $q_m\to q$ 强收敛，由取几乎处处子列及加常数后的 Fatou，
$E(q)\le\liminf E_m(q_m)$。对 $E(q)<\infty$，Jensen 给
$E_m(P_m q)\le E(q)+(\log 2)/(2m)$，因为删去的同格部分下界为 $-(\log 2)/(2m)$。因此初始 $E_m$ 一致有界。

$\Phi$ 有界，所以近优控制的总平方积分一致有界。取一条控制弱收敛子列 $u_m\rightharpoonup u$。上述能量估计和 $E_m\ge-\log2/2$ 给出时间导数的 $L^2$ 界。角宽至多 $2\pi$，均值由控制和初值有界。空间上由单调性和 Helly 得相对紧，时间上由导数界得等度连续，故可取轨道在 $C([0,T];L^2)$ 中强收敛。对任一 $E(v)<\infty$，$v_m=P_m v$，沿任意子区间有
$$
 \tfrac12[\|y_m-v_m\|_2^2]_a^b+\int_a^b E_m(y_m)\,dt
 \le\int_a^b\langle u_m,y_m-v_m\rangle\,dt+(b-a)E_m(v_m).
$$
传到极限，再对 $(v,E(v))$ 的图取可数稠密集，先对这些 $v$ 同时取逐点时间不等式，再按稠密性扩展，便得 (3)。解由次梯度单调性唯一。任意给定 $u$ 取 $u_m=P_m u$ 得强控制逼近及唯一轨道，兼证存在性。上极限按弱下半连续的成本，反向按这一逼近，故确定值有极限。

无穷时长节点按 Weyl 密度另作积分。上界将对数奇性从下截断，加入对角项并用角分布的紧性。下界可以对有界光滑密度的独立角用 Jensen，参考分布代价 $O(m)$，对数能量由独立两点的积分直接给出。任一有限能量分布以 Poisson 卷积逼近，因 $|1-r e^{\mathrm i\theta}|^2\ge r|1-e^{\mathrm i\theta}|^2$，对数能量收敛。故对每个无穷节点恰扣 $2r_v^2 E(q_v)$，常数零对应均匀分布。其余有限节点的已优化值对这些终点分布仍是一致 Lipschitz 的函数，可以在上、下界的紧性步骤中同时处理。最终以 $O_z(\epsilon)$ 的初值比较去掉 $\epsilon$。若 $z_a=1$，粒子能变化的归一化压力差由模式总数乘 $\beta|\Delta\omega_a|/n^2$ 控制，得连续延拓。因 (1) 的角积分精确，所述极限对精确 singlet 限制也成立。

## 可附加的正相互作用

先设全部 $z_a\ne1$。给定角的扭曲迹为复准自由泛函，单模收缩为 $z_a e^{\mathrm i\theta}/(1+z_a e^{\mathrm i\theta})$ 或其补，模统一有界。此处 $\theta$ 为相应模的群角或角差。由对角基和 CAR Wick 公式可知，在任一固定乘积的矩阵迹中，每条收缩边给 $1/n$ 及指标识别，任意一条跨环配对均使最终的归一化自由和至少少两幂。其他项为各单环的平面配对，剩余指标独立求和。因而对这类在角基下仍为同样指标收缩的群不变环，固定多迹的期望等于各单环平面值的乘积加 $O(n^{-2})$，误差对角一致。只对固定字长使用这一结论。这里不主张条件扭曲密度为正。

若自伴非负附加项为 $\sum Q_i^*Q_i$，各 $Q_i$ 是这种多迹的固定多项式，在每个确定角的平面值均为零，且其伴随亦有一致有界的平面值，则完整 Gibbs 态的附加归一化能量趋零。上界由正序，下界用原 Gibbs 试探。因此 (1) 的极限在附加 $n^2\sum c_i Q_i^*Q_i$ 后不变，$c_i\ge0$ 任意固定。精确投影的节点要求附加算符保其物理空间。例子是单节点不同种类的 $Q=\operatorname{tr}_n(c_1 c_2 c_1^* c_2^*)$，唯一非零配对交叉。若零恒等式对邻近非零粒子能也成立，可再次用连续性处理 $z_a=1$。

以上覆盖了归约中的无相互作用群罚项及一部分非对易偏差平方。不能把原 BFSS 的全部动态耦合视为这些偏差平方。特别是对固定角作 Wick 时所用的正**外权重**来自二次参考模型，添加一般相互作用后没有相同的正性证明。
