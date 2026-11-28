# 固定普通类型的稳定子分支

本 note 只处理原诊断类型
\[
\lambda=(9,9,9,0)\in\widehat{\mathrm{Spin}(9)}.
\]
目的不是重述一个标量 crossing packet，而是确定固定普通类型在 collinear stabilizer reduction 中实际需要的全部有限维 multiplicity sector。

## 精确分支

采用正交最高权约定。连续两次使用 multiplicity-free interlacing：
\[
\mathrm{Spin}(9)\downarrow\mathrm{Spin}(8)\downarrow\mathrm{Spin}(7).
\]

第一步，\(\mathrm{Spin}(9)\to\mathrm{Spin}(8)\) 的权
\(\mu=(\mu_1,\mu_2,\mu_3,\mu_4)\) 满足
\[
9\ge\mu_1\ge9\ge\mu_2\ge9\ge\mu_3\ge0\ge|\mu_4|.
\]
故恰有
\[
\mu=(9,9,r,0),\qquad r=0,1,\ldots,9,
\]
每个出现一次。

第二步，\(\mathrm{Spin}(8)\to\mathrm{Spin}(7)\) 的权
\(\nu=(\nu_1,\nu_2,\nu_3)\) 满足
\[
9\ge\nu_1\ge9\ge\nu_2\ge r\ge\nu_3\ge0.
\]
因此 \(\nu=(9,s,t)\)，其中对给定 \(r\)，有
\(r\le s\le9\) 及 \(0\le t\le r\)。固定 \((s,t)\) 后，允许的中间权恰为
\(t\le r\le s\)，故重数是 \(s-t+1\)。得到精确分支
\[
\boxed{
\left.V_{(9,9,9,0)}\right|_{\mathrm{Spin}(7)}
=\bigoplus_{s=0}^{9}\;\bigoplus_{t=0}^{s}
(s-t+1)\,V_{(9,s,t)}.
}
\tag{1}
\]
总的 Spin(7) intertwiner multiplicity 为
\[
\sum_{s=0}^{9}\sum_{t=0}^{s}(s-t+1)
=\sum_{s=0}^{9}\frac{(s+1)(s+2)}2
=220.
\tag{2}
\]

这 220 是固定普通类型在 collinear stabilizer 上的完整表示重数，不是开放渠道数，也不是本征态简并数。

## Casimir 数据

在标准归一化
\(C_{B_n}(\lambda)=\sum_i\lambda_i(\lambda_i+2\rho_i)\)、
\(\rho_{B_n}=(n-\tfrac12,n-\tfrac32,\ldots,\tfrac12)\)，以及
\(C_{D_4}(\mu)=\sum_i\mu_i(\mu_i+2\rho_i)\)、
\(\rho_{D_4}=(3,2,1,0)\) 下，
\[
C_9(9,9,9,0)=378,
\qquad
C_8(9,9,r,0)=252+r(r+2).
\tag{3}
\]
对 Spin(7) 权 \((9,s,t)\)，
\[
C_7(9,s,t)=126+s(s+3)+t(t+1).
\tag{4}
\]
这些数值可直接代入固定型约化的对角稳定子生成元；但完整 collinear 角动量仍是
\[
C_8(T)=C_8(S^{\rm fast})+C_8(J^{\lambda})
-2\sum_A S_A^{\rm fast}\otimes(J_A^{\lambda})^t.
\tag{5}
\]
不能把 (3) 中的父 Casimir 单独当作有效离心势，也不能忽略 fast–parent 的耦合项。

## 对 crossing 计算的含义

固定 \((9,9,9,0)\) 时，正确的 collinear coefficient space 是
\[
\operatorname{Hom}_{\mathrm{Spin}(7)}
\bigl(V_{(9,9,9,0)},\mathcal F_{\rm fast}\bigr),
\]
并须进一步按式 (1) 中的 220 个稳定子重数块组织。特别地：

1. 只取 Spin(8) singlet 或 Spin(7) singlet 的 invariant seed 不足以代表这个固定普通类型。
2. 将一个固定方向的 transverse packet 直接群平均，可能相干消去其 leading transition；必须在完整 intertwiner space 上先构造约化算子，再判断其 kernel。
3. 近 collinear 的逆平方项由 (5) 决定。它是 fast 与父表示耦合后的矩阵算子，不是一个可预先指定的标量球谐阶数。

因此下一步真正需要的表示论对象已明确：在完整 fast occupation/Clifford fiber 中计算每个 \(V_{(9,s,t)}\) 的 multiplicity 与矩阵元，并将其代入 (5) 的有限矩阵 radial operator。只有这个 fixed-type operator 的传播或 resolvent 估计，才可能接回原 \((9,9,9,0)\) 诊断扇区。

## 范围

这是精确的群表示分支与 Casimir 账本。它没有计算 \(\mathcal F_{\rm fast}\) 中各稳定子类型的重数，没有证明 crossing 矩阵单射，没有得到实际 BFSS 的辐射下界或谱结论。高权旋转井 \((k,k,0,0)\) 的任意阶准模仍只否决先前的全扇区固定多项式 CAP 关口，不替代这里的固定 \((9,9,9,0)\) 约化。
