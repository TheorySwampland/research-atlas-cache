# 小角复面源的伸缩速度

ising-c4-10 内部 tilt。采用[实正面源 (1)–(6)](speed.md)、[端点上盖](marginal.md)、t13s [双曲线 (1)–(3)](../../20261211-tangent-uniqueness/field/wedge/hyperbola.md)和[场单位导数 (1)](../../20261211-tangent-uniqueness/field/wedge/unit.md)的候选输入。此处 $H(z)=q(z)-Dq(z)[z]$，$q(z)=\mathcal L_X(e^{X(z)})/E e^{X(z)}$ 为远端磁荷的全纯延拓。

设 $z=h+\mathrm i u$ 为复面窗，$|u|\le t h$，$0\le t<1$，取
$$
      a=\sqrt{h^2-u^2},\qquad
      \lambda=\sqrt{\frac{1+t^2}{1-t^2}},\qquad
      \theta=\arctan t .
$$
$T_s$ 为光滑面流，初时恒等，初速度 $v$。则
$$
 \boxed{\quad
       \left|\partial_s|_0 q((T_s)_\# z)\right|
                \le C\lambda^3\operatorname{Lip}(v)\, H(a).
       \quad}                                                       \tag{1}
$$
当 $\sin\theta<\sqrt2-1$ 时，存在仅依赖 $\theta$ 和模型的 $C_\theta$ 使
$$
           \left|\partial_s|_0 q((T_s)_\# z)\right|
             \le C_\theta\operatorname{Lip}(v)\,\Re H(z).          \tag{2}
$$
故对给定流，若沿程 Lipschitz 常数的积分为 $l$，末端为 $\widetilde z$，则
$$
    e^{-C_\theta l}\Re q(e^{C_\theta l} z)
                \le\Re q(\widetilde z)
                \le e^{C_\theta l}\Re q(e^{-C_\theta l} z).
                                                                    \tag{3}
$$
复面窗先取光滑紧支。仅用有界紧支时可直接沿推前在原坐标微分，或作逼近再使用 (3)。所有结论是同一空间运动，窗的实部和虚部都按质量推前。

## 复删除与形变

[伸缩稿 (3)](speed.md#两点正测度和填回其它内场)在有限图上对镜面复源仍是解析恒等式。按双曲线 (1)、(3)，在每份固定反号根删图 $D\le G$ 上，
$$
     |R_D(z)|\le R_D(a),\qquad
     |m_o^G(z)-m_o^D(z)|\le\lambda(m_o^G(a)-m_o^D(a)).
$$
镜面站没有被删除。保留同样的磁化远距归一，平均后取极限，故远腿的复核相对于实正 $J_a$ 有总变差上盖 $\lambda J_a$。两枚面标上的源还各自满足 $|z|\le\lambda a$。因此
$$
 \left|\partial_s|_0 q((T_s)_\# z)\right|
         \le \lambda^3\operatorname{Lip}(v)\iint d\beta_a .
$$
就一个可测集合 $E$ 限制第一面标时，相应部分的绝对值还至多为
$C\lambda^3\operatorname{Lip}(v)q(a\mathbf1_E)$，由端点上盖。全体配对直接应用[实速度 (1)](speed.md)得 (1)。

在有限格胞上，若 $z_i$ 来自 $z$ 的格胞积分，则双曲线参考场可以用实际的 $\sqrt{(\Re z_i)^2-(\Im z_i)^2}$，而后按 Lebesgue 微分收敛到 $a$。这一步在磁化差上用精确参考场。分母由[钟模型 (4)](../../20261211-tangent-uniqueness/field/wedge/README.md#两份自旋给出一个钟模型)模至少一。固定远窗、固定两高度时可传到格极限，分离两标上的高度极限和余下标记的碰撞按伸缩稿的完整图 Wick 上盖。真实比较核有 $k(z,w)q(a)$ 上盖，乘速度和位移后只剩可积二点。固定剂量的有号远端逼近也可用于复源，分成实部、虚部即可。运动远窗一项仍消失，删图归一配分比模至多一。这样可按正负测试的弱极限或直接按分离配对传递总变差比较。

## 换场单位

分解 $z=e^{\mathrm i\theta} f_++e^{-\mathrm i\theta} f_-$，$f_\pm\ge0$，$f=f_++f_-=h/\cos\theta$。在 $\theta=0$ 只取一色。显然 $a\le f\le\lambda a$。对非负实窗有
$$
              D H(f)[w]=-D^2q(f)[f,w]\ge0\qquad (w\ge0)
$$
由 GHS。故 $H(a)\le H(f)$。由 t13s 场单位导数 (1)，
$$
       \Re H(z)\ge
       \cos\theta\,\frac{(1-2\sin^2\theta)^2}
                        {(1-\sin^2\theta)^2}
             (1-6\sin^2\theta+\sin^4\theta)\,H(f) .
$$
有限图结论用同一面正窗及磁荷逼近直接传递，系数在 (2) 的范围内严格正。因此 (1) 给 (2)。沿流同时对场单位以正负两种速度调整，复角度不变。用
$$
   \partial_\tau[e^{-\tau}q(e^\tau z)]
                                  =-e^{-\tau}H(e^\tau z)
$$
即得 (3)。

这里只在 $\arcsin(\sqrt2-1)$ 以下取得与真实相同角度的单位损失。对 $\theta=\pi/6$ 的同向小源，$H(a)$ 含非零三次项而 $\Re H(z)$ 从五次开始，故 (1) 不能直接证明临界角的 (2)。更大角度的统一实部比较已知会直接要求两律相同，见[角度限制 (3)](../../20261211-tangent-uniqueness/field/sector/order.md#一个不能越过的角度)。
