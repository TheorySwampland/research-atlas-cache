# 无标记的二值检验与薄环上的实际符号

Lacia，ising-12。沿用[给定环带 (1)–(5)](buffer.md)及其候选前提，模型仍是固定最近邻单位键三维 Ising 的临界零场无限自由态。本页重新取分隔半径 $s=R$，$J$ 和 $u$ 随之按该稿定义，即 $u$ 覆盖 $J$ 至 $I_R$ 间的一整圈，$\delta$ 仍固定。$b,d$ 只记录暴露于球外的上壳和下壳，分别按同一图样空间编号。$p=Re_0$ 在上壳内。这里只使用缓冲稿关于真空的公式，不用该稿壳外标记界 (1)。

## 一份倾斜与二值判定

令 $\mu(u,b,d)=\Pr(u,b,d)$，$e_b(a)=\sqrt{\Pr(a\mid u,b,b)}$，$r_{bd}=\langle e_b,e_d\rangle$，省略 $e,r$ 对 $u$ 的依赖。置
$$
    w(u,b,d)=r_{bd}^{-2},\qquad d\nu=\frac{w}{E_\mu w}\,d\mu.
$$
按[缓冲稿 (3)](buffer.md#响应的有限覆盖)，将中间格壳半径改为 $\lfloor(1-\delta/2)R\rfloor$，仍有 $1\le w\le C_\delta$ 及逐 $u$ 响应有限覆盖。下面是完整 C 的一个充分条件。对某列固定 $\delta\downarrow0$ 分别要求
$$
   \boxed{\qquad
      \limsup_{R\to\infty}\ \sup_{A}
        \nu\big(\mathbf1_{A_u}(b)\ne\mathbf1_{A_u}(d)\big)
                         \le\tfrac12 .
      \qquad}                                                     \tag{1}
$$
每个 $u$ 可任选一个壳事件 $A_u$。未证明整份 (1)。末节证明一族支撑上的实际符号。

对任意 $h(u,b)\in[-1,1]$，给不同 $(u,b)$ 独立抽取均值为 $h(u,b)$ 的随机符号。当 $b\ne d$ 时两符号的乘积平均恰为 $h(u,b)h(u,d)$。对 $b=d$ 最多多出一。下壳有至少 $cR^2$ 枚站，逐站给定上壳后按有限能量，其等于上壳镜像的概率至多 $e^{-c'R^2}$。故 $\nu(b=d)\le C_\delta e^{-c'R^2}$。于是 (1) 等价于
$$
          \inf_{|h|\le1} E_\mu[w h(u,b)h(u,d)]\longrightarrow 0.     \tag{2}
$$
逆向直接取事件符号。即使对每个 $u$ 另取 $\nu(\cdot\mid u)$ 归一，只要外层仍按真实 $\Pr(u)$ 平均，(2) 的零极限也不变，因为 $E_\mu(w\mid u)$ 有共同的正上、下界，且各 $u$ 可取零测试。

## 标记只读任意小的极帽

固定 $0<t<1/8$。取
$$
 \Lambda_{t,R}=\{(\lfloor\sqrt{R^2-|z|^2}\rfloor,z): |z|\le tR\},
 \qquad
       m(b)=\frac{1}{|\Lambda_{t,R}|\sqrt g}
                         \sum_{x\in\Lambda_{t,R}} b_x,\qquad
       m_L=(-L)\vee(m\wedge L).
$$
每个取整点再沿正法向一步都在球外，故 $\Lambda_{t,R}\subset S$。设 $V_{t,L}$ 是把[内盘复制](gauge.md)中归一化标记 $\sigma_p/\sqrt g$ 换成 $m_L$ 所得的磁波。则
$$
           \limsup_{R\to\infty}\|V_{t,L}-V\|
                     \le C\sqrt t+C_t/L .                          \tag{3}
$$
确实，格点 $x$ 的波是整层条件均值乘真空再除以 $\sqrt g$，与 $p$ 点波之差的范数平方恰为
$$
            [G(2x_0e_0)+G(2Re_0)-2G(x-\theta p)]/g .
$$
由[全格相对梯度输入](../../20261211-tangent-uniqueness/higher/fusion.md#结论与假设)及固定倍径比较，上式至多 $C(t+1/R)$。先对 $x$ 平均。由[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)，某个 $p_*<3/2$ 使两点除以 $g$ 后至多为 $C(R/(1+|z-z'|))^{p_*}$。这些点由平面投影单射编号，求和给 $E m^2\le C_t$。由上引[四点配对上界](../../20261211-tangent-uniqueness/higher/fusion.md#结论与假设)有 $E m^4\le3(E m^2)^2$。重复点用 $\sigma^2=1$ 也成立。截断损失的二次范数至多 $C_t/L$，条件均值是压缩，得 (3)。

在[缓冲稿 (4)](buffer.md#一条有界标量检验)中改用两枚向量 $(T,V_{t,L})$。此时 $\mu^u_{ij}=\mu\, m_L(b)^i m_L(d)^j$，故只需把
$$
          h(u,b)=\frac{h_0(b,u)+m_L(b)h_1(b,u)}{1+L}
$$
代入 (2)。固定 $t,L$ 即有[该稿 (5)](buffer.md#一条有界标量检验)的负部迹趋零。$V_{t,L}$ 的范数平方并不强行置一，直接在[内盘复制 (5)](gauge.md#稳定性)中使用实际范数平方。$D$ 的迹误差至多为 (3)，由偏迹收缩。对每个固定的有界图测试，先送 $R$ 至无穷，再送 $L$ 至无穷，最后送 $t$ 至零，即得所需 $Y^\circ(X)\le0$。这证明 (1) 的充分性。证明其实只需要 (2) 在上述两项响应和上成立。

## 任意过去下的局部赔率

采用[任意共同钉值交叉比](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)和[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)，令 $\alpha>1/2$ 为 $\sqrt{G(Re_0)/G(re_0)}\le C(r/R)^\alpha$ 的共同指数。固定 $u$，若只改变一份壳在一只半宽 $l$ 的格盒内的图样，$1\le l\le R$，则
$$
              |\Delta w|\le C_\delta(l/R)^\alpha .                 \tag{4}
$$
确实改变 $b$ 时，在 $e_b^2$ 的条件概率里同时改变这只盒及其镜像的相应站，各次把其它壳站和 $u$ 固定。目标 $a$ 离两盒内所改站至少 $\delta R-1$。小 $l$ 时交叉比给出逐 $a$ 的对数比界 $C_\delta(l/R)^\alpha$，从而 $\|\Delta e_b\|_2$ 也有该界。大 $l$ 时增大常数即可。用 $r\ge c_\delta$ 得 (4)，对 $d$ 相同。

令 $H$ 是已指定的任意部分壳自旋，允许来自两侧。下一份 $I$ 是一只半宽 $l$ 的盒中任意一组未指定壳站。记 $\mu_u,\nu_u$ 为给定 $u$ 后的条件律。对任意 $I$ 上图样 $i$，
$$
   \boxed{\quad
   \left|\log\frac{\nu_u(i\mid H)}{\mu_u(i\mid H)}\right|
     \le C_\delta (l/R)^\alpha(1+\log(R/l)).
      \quad}                                                      \tag{5}
$$
为证，固定一枚参考壳图样。把 $w$ 所读的两份实际壳站在以该盒为心、半宽 $L$ 的格盒内一律换成参考符号，得到 $w_L$。由 (4)，$\|w-w_L\|_\infty\le C_\delta(L/R)^\alpha$，同时动两壳只要逐个动。图样替换仅用于构造函数，不改变测度。取 $L_0=C_0 l$，$L_j=2^jL_0$，到 $L_m$ 罩住全部壳为止。若 $l$ 已与 $R$ 可比，结论由 $w$ 的两界直接得出。否则展开
$$
       w=(w-w_{L_0})+\sum_{j<m}(w_{L_j}-w_{L_{j+1}})+w_{L_m}.
$$
首项以一致范数支付，末项给定 $u$ 后确定。第 $j$ 项的范数至多 $C_\delta (L_j/R)^\alpha$，只读距离 $I$ 至少 $L_j-l$ 的站。给定 $u,H$，比较再给定 $i$ 和不给定 $i$ 的两种期望，用交叉比得该项期望之差至多
$$
       C_\delta (L_j/R)^\alpha(l/L_j)^\alpha=C_\delta(l/R)^\alpha.
$$
最后一级若 $L_j>R$ 可直接用有界性估范数。相加得 $E_\mu(w\mid u,H,i)$ 与 $E_\mu(w\mid u,H)$ 的差，两者至少一，其比正是 (5) 中的概率比。

## 一圈及少量小片

给定 $u$，取两壳上任意 $n$ 只半宽 $l$ 的格盒中的站集 $D$。可以按已读记录依次选择，每一步读数也可只用盒中部分站。以 $D$ 表读出的完整历史。由 (5) 及相对熵链式法则，
$$
  \boxed{\quad
   \operatorname{KL}((\nu_u)_D\Vert(\mu_u)_D)
     +\operatorname{KL}((\mu_u)_D\Vert(\nu_u)_D)
       \le C_\delta n(l/R)^{2\alpha}(1+\log(R/l))^2 .
       \quad}                                                     \tag{6}
$$
每步的有界对数比误差为 $z$ 时，两个方向相对熵均由卡方散度上盖为 $C_\delta z^2$。允许自适应选盒时，先给出每个选中盒内所用的完整图样，再遗忘非必要部分。历史相同时下一步选择相同。

因此若事件 $A_u$ 只需 $n$ 只这样的盒读取，镜像另用 $n$ 只，便有
$$
   \nu\big(\mathbf1_{A_u}(b)\ne\mathbf1_{A_u}(d)\big)
        \le\tfrac12+C_\delta\sqrt n(l/R)^\alpha(1+\log(R/l)).       \tag{7}
$$
确实给定 $u$ 后，$\mu_u$ 仍是先给定整层、再独立同律抽两壳的混合。每个条件 Bernoulli 参数 $p'$ 给异判概率 $2p'(1-p')\le1/2$。用 (6) 与 Pinsker 后按 $\nu$ 的 $u$ 边际平均。$l/R\to0$ 且 $n=O(R/l)$ 时误差趋零，故任意固定条数、总长 $O(R)$、厚度 $O(l)$ 的纬圈、子午线或其它可求长曲线邻域，都有 (1) 的单侧符号，允许随 $u$ 改变位置。因为按弧长每 $l$ 取一盒即可。更一般地只要 (6) 的右端趋零就成立。

**界限。** 直径 $o(R)$ 的极帽和薄环上，(7) 已能处理任意二值角向测量。但由 (3) 恢复原点波时，测试还乘有两项内盘响应，通常读整份半壳。覆盖面所需盒数为 $O((R/l)^2)$，(6) 的已知指数不够。未将 (7) 用在这些响应上，也未从旋转不变推出它们支在有限条曲线附近。
