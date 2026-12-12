# 镜面内球展开中的一枚竖键

ising-04，Lacia。沿用 [外壳 (1)–(4)](shell.md) 的同一实际切线双层、$a,b,n,x_h,y_k,F_i,w_R,P_R$ 与候选输入。另用 [奇磁投影 (1)–(3)](triple.md) 及 [折叠反向关联 (3)](../remainder.md#折叠标签的负关联)。写 $Z_r=X(r\,\cdot)/g(r)$。不设伸缩律。

## 内球的三项

设 $L\ge C_*$ 固定，$R=Lr$，$V_R=V(\mathbf1_{B_R})$，
$$
    Z_R^\circ=\langle e^{tV_R}\rangle_{w_R},\qquad
    N_j=\frac1{j!}\langle F_1 F_2 V_R^j\rangle_{w_R}.
$$
$Z_R^\circ$ 与重标后的先验 $Z_r$ 不同。对固定正 $h,k$ 有
$$
               P_0=\frac1{Z_R^\circ}\sum_{j\ge0} t^j N_j,\qquad
                   N_0=P_R,\qquad N_j\ge0 .                       \tag{1}
$$
这是按镜面折叠后，每对竖键写成
$$
           X_1(z)X_2(z)+X_1(\theta z)X_2(\theta z)
                       =2[S_1(z)S_2(z)+T_1(z)T_2(z)]
$$
的非负展开。可用镜面对称变动的有界作用域先取原格极限，乘以小窗而后趋点。为说明 (1) 的收敛，先在分离窗同时展开两层未折叠磁积，按非负项用两倍剂量的和支付各阶尾。两倍剂量的未截断积对每层内互异点有共同上盖，按 [外壳稿第一节](shell.md#记号和上盖) 的撤球证明连续。具体地，给 $V_R$ 的系数以任意有界复参数，模按正实参数的未截断积乘有限配分比上盖。在正轴已有分离小窗趋点时的连续极限，故全纯正规族使每个系数也收敛。再恢复折叠的有限线性组合，正系数逐项保留。每个固定 $h,k$ 的正分母只是常数。由外壳稿 (3) 知 $Z_R^\circ=1+O_t(R^3K(R))$。

下列结论在任意 $r\downarrow0,\ Z_r\to Z$ 的列上成立。先在每个 $r$ 让 $h,k$ 趋零，两个步长无需可比。对 $a,b$ 如外壳稿第一节，
$$
 \boxed{\quad
      \lim_{r\downarrow0}\limsup_{h,k\downarrow0}
       \left|\frac{N_1}{r K(r)^2}
             -2P'_X(t)\int_{B_L\cap H} l_a(z)l_b(z)\,dz\right|=0 .
       \quad}                                                       \tag{2}
$$
这里两份斜率都用 $Z$ 在同一 $a,b$ 上计算。对高阶项取一枚非负测试 $\psi\in C_c^\infty(\mathbb R^3\times\mathbb R^3)$，支在 $a,b$ 不共线处，即 $a\times b\ne0$。令 $n=(a\times b)/|a\times b|$，按每对 $a,b$ 用各自的镜面，在测试支撑上统一选择 $C_*$。则
$$
 \boxed{\quad
    \lim_{r\downarrow0}\limsup_{h,k\downarrow0}
          \iint \psi(a,b)
              \frac{\sum_{j\ge2} t^j N_j}{r K(r)^2}\,da\,db=0 .
       \quad}                                                       \tag{3}
$$
用这种测试是为了控制法向差商，不必先假设任意掩膜下的双磁核在每张切面有二阶导数。

## 一枚竖键和近碰撞

第一次插入写作
$$
         N_1=2r^3\int_{B_L\cap H}
             \sum_{U=S,T}
           \left\langle F_1 U_1(rz) F_2 U_2(rz)\right\rangle_{w_R}
                                                                  dz .
                                                                    \tag{4}
$$
先在 $|z|<L/2$ 保持 $w_R$。对 $L/2\le |z|\le L$，在积分中换成 $w_{2R}$，有误差
$$
      O_L\!\left((K(R)/R)^2[R^3K(R)]^2\right)=o_L(rK(r)^2).
$$
这是 [外壳恢复](shell.md#按壳恢复) 的同一估计。两项 $S,T$ 先合并回该环带的 $V$，它及新增外壳指数减一各付一次外壳稿 (3)，两份 $F_i$ 用该稿 (2) 于 $R/4$。下文记 $D=R$ 或 $2R$，按以上两区取。

置 $B_i=F_i U_i(rz)$，$\tilde h=h/r,\ \tilde k=k/r$，
$$
 d_a=\min(1,|z-a-\tilde h n|,|z-a+\tilde h n|),\qquad
 d_b=\min(1,|z-b-\tilde k n|,|z-b+\tilde k n|).
$$
有非负费用 $J_1,J_2$，对全部 $u\ge D$，
$$
 \begin{aligned}
    \|E[B_i\mid\mathcal E_u]\|_\infty
            &\le C_L\frac{K(r)}r\,g(u) J_i,\\
    J_1 J_2 &\le C_L(1+d_a^{-1-2\beta}+d_b^{-1-2\beta}).
 \end{aligned}                                                       \tag{5}
$$
$\mathcal E_u$ 针对相应的一层。证明先在 $Z_r$ 单位上处理 $u=D$。全部点与条件边界有固定余量。若 $z$ 远离 $a,b$，每个 $J_i$ 可取一，镜奇差商按磁点导数计。若 $z$ 靠近 $a$，用 [近对扣项 (4)](residual.md#只扣最近点)。

* $U=T$ 时，$B_1$ 的 $T_1(x_h)/h$ 与 $T_1(rz)$ 可付 $C_L d_a^{-1-2\beta}$。$B_2$ 的 $S_2(x_h)$ 与 $T_2(rz)$ 中最近对的裸核严格抵消，因为反射两点不改 $K$，偶奇组合的未耦合二点为零。剩余项只花常数。
* $U=S$ 时，$B_1$ 的 $T_1(x_h)/h$ 与 $S_1(rz)$ 有同一裸核抵消，剩余项至多 $C_L d_a^{-1}$。$B_2$ 的偶偶对直接付 $C_L d_a^{-2\beta}$。

具体地，若 $d_a\ge2\tilde h$，沿差商线段使用一次磁导数。在线段上任一点到 $z$ 及其镜像的距离均至少为 $d_a/2$，按半轴分开后各自距相应端点至多 $\tilde h$。否则直接用 $1/\tilde h\le2/d_a$。对被扣核的差商，先在每个位置扣去无条件两点乘远点，再分别估余项。还要对远处 $b$ 的镜奇差商用上盖时，可先给 $b$ 一只与近对分离的固定小盒，磁导数的代表有固定上盖，近对在另一小盒中先做中心化及偶混合。以上只对每层的各项分别使用一个 $z$ 或 $\theta z$，没有在同一层同时插入两个靠得很近的镜像。$z$ 靠近 $b$ 时交换两层。由 $B_i$ 在整层翻号下为奇，在 $D$ 以上继续用一般混合，多得 $g(u)/g(D)$。恢复单位即为 (5)。$1+2\beta<3$，故在有界 $z$ 域内这些乘积的积分一致绝对连续，包括移动的碰撞点。

## 先把外部移到固定距离

对 $D\le u\le1$，比较 $w_u$ 和 $w_{2u}$。由 (5) 与 [壳指数费用 (3)](shell.md#镜奇与翻号偶的两枚磁标)，
$$
    \frac{|\langle B_1B_2\rangle_{w_u}
             -\langle B_1B_2\rangle_{w_{2u}}|}{(K(r)/r)^2}
                  \le C_L J_1J_2\,u^3 K(u)^2 .
$$
壳内的条件代表只需 (5)，余下权在壳外，故无需给外侧原场加一致的图样概率下界。固定小 $\epsilon>0$，从 $D$ 到 $\epsilon$ 倍增，最后一档可不足两倍。按 $4\beta<3$ 求和，总误差在 $z$ 上积分后至多 $C_L\epsilon^{3-4\beta}$。这一操作避免了将秩一投影的误差直接乘以发散的 $K(R)$。

在 $w_\epsilon$ 下，对每个分离的 $z$ 先送 $h,k\downarrow0$，磁点导数存在。按 [秩一公式 (2)](triple.md#奇磁投影)，给定每层 $B_\epsilon$ 外资料后，有
$$
  \frac r{K(r)} E[B_i\mid\mathcal E_\epsilon]
     = c_i(Z_r,z) E[X_i(0)\mid\mathcal E_\epsilon]
                                 +O_{\epsilon,L,z}(r^\xi).
$$
对 $U=T$，$c_1,c_2$ 分别是 $Z_r$ 的 $l_a,l_b$。确实在 $Z_r$ 单位下，$T_1(x_h)/h$ 给法向导数，$S_1(y_k)$ 给镜上磁点，$T_1(rz)$ 给奇投影的差；反射对称性使后者的两项给同一斜率。$U=S$ 时 $c_i=0$，因整组关于镜面为奇。单位核对为 $g(r)^3/r$ 乘以投影中 $X_i(0)/g(r)$；误差的外端值为 $g_{Z_r}(\epsilon/r)=g(\epsilon)/g(r)$。

两层条件代表相乘、在 $w_\epsilon$ 下平均，给主项 $c_1 c_2\lambda_{w_\epsilon}(0)$。对固定 $\epsilon$ 时，(5) 可支付去掉各个碰撞邻域，或先在分离紧集使用投影再让邻域缩小。由 $Z_r\to Z$ 及 [奇投影连续性](triple.md)，先送 $r$ 再送 $\epsilon$ 到零。此时 $\lambda_{w_\epsilon}(0)\to P'_X(t)$，由 [小球撤去的费用](wall.md#连续版本)。合并 (4) 得 (2)。这些界对固定形状紧集一致，故亦可先在 $a,b$ 上乘测试积分。

## 两枚以上竖键

只在内球将剂量暂换为 $\tau_R=1/(R^3K(R))$。令 $w'=w_R+\tau_R\mathbf1_{B_R}$。缩放 $R$ 到单位球，全部剂量有界，故 $\langle e^{\tau_R V_R}\rangle_{w_R}\le C$，且 $\langle X_1(x')X_2(y')\rangle_{w'}\le C K(R)$，对位置一致。用 (1) 的非负性及折叠标签反向关联，
$$
 0\le\sum_{j\ge2} t^j N_j
   \le C(t/\tau_R)^2 \langle F_1F_2\rangle_{w'}
   \le C(t/\tau_R)^2 K(R)
           \frac{\langle T_1(x_h) T_2(y_k)\rangle_{w'}}{h k}.
                                                                    \tag{6}
$$
$\tau_R>t$ 只需 $r$ 充分小，$w'$ 仍关于每张所用镜面对称。

记 $\Pi(u,v)=\langle X_1(u)X_2(v)\rangle_{w'}$。在测试支撑上，$n(a,b)$ 光滑。将 (6) 末项的商按 $\psi$ 积分时，它正是
$$
        \frac1{4h k}
          \sum_{\sigma,\eta=\pm1}\sigma\eta
          \iint\psi(a,b)
            \Pi(r a+\sigma h n(a,b),\,r b+\eta k n(a,b))\,da\,db .
$$
$\Pi$ 不随镜面转动而改变模型，因为内球与外侧掩膜固定。把 $n$ 在支撑以外作光滑紧支延拓。对 $\tilde h,\tilde k$ 小，$(a,b)\mapsto(a+\sigma \tilde h n,b+\eta\tilde k n)$ 是微分同胚。换元到 $\Pi(r a,r b)$，四个测试推前后带符号相加，其一次范数至多 $C_\psi \tilde h\tilde k$，由推前关于两个参数的混合导数在小紧段有界。故整项至多 $C_\psi K(R)/r^2$。这个界没有对 $\Pi$ 的导数作假设。代回 (6)，除以 $r K(r)^2$ 得上盖
$$
       C_{\psi,t} \frac{R^6 K(R)^4}{r^3K(r)^2}
                        \le C_{\psi,t,L}\,r^3K(r)^2\to0 .
$$
证 (3)。

本页的三项是关于给定内球的局部展开。把常数项及一次项在 $L\to\infty$ 后合并、传到 [镜面余项的实际径向增量](fraction.md)，还要用非零距离上两镜面差商的识别。
